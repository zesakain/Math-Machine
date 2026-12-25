# Bab 15.1 A — Proyek akhir: Vulkan compute ke buffer dan kembali ke CPU

Pada proyek ini kita menguji rantai nyata Vulkan yang lengkap tetapi kecil: discovery, logical device, buffer, memory, descriptor, shader SPIR-V, pipeline, command buffer, submit, synchronization, readback dan cleanup.

Harness CI menargetkan implementasi **software Vulkan** yang melaporkan perangkat CPU (Lavapipe dari Mesa), jika paket tersedia. Ini bukan uji GPU fisik, WSI, renderer fotorealistik, Ray Tracing extension, atau Vulkan CTS. Kita menjaga klaim sesuai hasil aktual.

## GEV15.01 — Kontrak workload dan oracle

Gunakan array 257 integer unsigned 32-bit. Input index $i$ ialah nilai $i$, hasil perangkat harus

```math
y_i=3i+7,\qquad 0\le i<257.
```

Karena $i\le256$, hasil maksimum 775, tidak melampaui representasi uint 32 bit.

Dengan workgroup size 64, jumlah group adalah

```math
\left\lceil\frac{257}{64}\right\rceil=5.
```

Ada 320 invocation sehingga 63 di luar domain. Shader memeriksa index terhadap length buffer. Tidak ada pembacaan/penulisan pada invocation di luar domain.

Sumber oracle terpisah adalah perhitungan host $3i+7$; kita memeriksa semua 257 hasil, bukan hanya pixel atau nilai pertama.

## GEV15.02 — Shader dan interface storage buffer

Shader GLSL berikut menggunakan binding 0, set 0 dan std430 storage. Runtime array `value[]` mempunyai jumlah elemen yang berasal dari descriptor range.

Marker shader menjalankan glslangValidator ke SPIR-V dan spirv-val pada target Vulkan 1.0. Satu modul dipakai juga oleh host C++ proyek.

<!-- glsl-comp-test: gev-capstone-storage -->
```glsl
#version 450
layout(local_size_x=64, local_size_y=1, local_size_z=1) in;
layout(set=0, binding=0, std430) buffer Data {
    uint value[];
} data_buf;
void main() {
    uint i=gl_GlobalInvocationID.x;
    if (i < uint(data_buf.value.length()))
        data_buf.value[i]=data_buf.value[i]*3u+7u;
}
```

Setiap invocation menulis slot sendiri, dan tidak membaca slot lain. Tidak diperlukan workgroup barrier untuk operasi ini. Interaksi perangkat ke host tetap membutuhkan dependency dan penyelesaian queue.

Shader source bukan executable CPU. Biner SPIR-V yang divalidasi masih memerlukan shader/device capability, pipeline, dan valid usage saat dijalankan.

## GEV15.03 — Host program, memory dan sinkronisasi

Program berikut meminta core Vulkan 1.0 dan memilih perangkat CPU dengan compute queue. Ia menuntut validation layer dan debug utils agar diagnostic error dapat dihitung. Memory dipilih dengan flag HOST_VISIBLE|HOST_COHERENT; jika tidak tersedia, fixture gagal dan tidak menebak jalur noncoherent.

Kita mengisi buffer melalui mapping, kemudian submit command. Tulis host yang selesai sebelum submit memperoleh dependency host→device yang dijamin submission. Shader kemudian menulis buffer. Barrier dari COMPUTE_SHADER/SHADER_WRITE menuju HOST/HOST_READ membuat hasil tersedia/visible sesuai aturan. Fence membuktikan penyelesaian submit sebelum host membaca. Coherent memory tidak memerlukan invalidate untuk cache host, tetapi bukan pengganti penyelesaian atau dependency.

Program menjaga resource hidup sepanjang seluruh command dan menghancurkannya dalam urutan aman. Jika device creation atau call gagal, fixture melaporkan failure.

<!-- vulkan-compute-test: gev-capstone-storage -->
```cpp
#include <vulkan/vulkan.h>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
std::atomic<int> validation_errors{0};
VKAPI_ATTR VkBool32 VKAPI_CALL debug_report(
    VkDebugUtilsMessageSeverityFlagBitsEXT severity,
    VkDebugUtilsMessageTypeFlagsEXT,
    const VkDebugUtilsMessengerCallbackDataEXT* data,
    void*) {
    if (severity & VK_DEBUG_UTILS_MESSAGE_SEVERITY_ERROR_BIT_EXT) {
        ++validation_errors;
        std::cerr << "Validation error: " << data->pMessage << '\n';
    }
    return VK_FALSE;
}
void check(VkResult result, const char* what) {
    if (result != VK_SUCCESS)
        throw std::runtime_error(std::string(what)+" VkResult="+
                                 std::to_string(static_cast<int>(result)));
}
void require(bool condition,const char* msg) {
    if (!condition) throw std::runtime_error(msg);
}
template<class T>
T init(VkStructureType type) {
    T x{};
    x.sType=type;
    return x;
}
struct State {
    VkInstance instance{};
    VkDebugUtilsMessengerEXT messenger{};
    PFN_vkDestroyDebugUtilsMessengerEXT destroy_debug{};
    VkDevice device{};
    VkBuffer buffer{};
    VkDeviceMemory memory{};
    VkDescriptorSetLayout set_layout{};
    VkDescriptorPool pool{};
    VkPipelineLayout layout{};
    VkShaderModule shader{};
    VkPipeline pipeline{};
    VkCommandPool commands{};
    VkFence fence{};
    void* mapped{};
    ~State() {
        if (device) {
            (void)vkDeviceWaitIdle(device);
            if (mapped) vkUnmapMemory(device,memory);
            if (fence) vkDestroyFence(device,fence,nullptr);
            if (commands) vkDestroyCommandPool(device,commands,nullptr);
            if (pipeline) vkDestroyPipeline(device,pipeline,nullptr);
            if (shader) vkDestroyShaderModule(device,shader,nullptr);
            if (pool) vkDestroyDescriptorPool(device,pool,nullptr);
            if (layout) vkDestroyPipelineLayout(device,layout,nullptr);
            if (set_layout) vkDestroyDescriptorSetLayout(device,set_layout,nullptr);
            if (buffer) vkDestroyBuffer(device,buffer,nullptr);
            if (memory) vkFreeMemory(device,memory,nullptr);
            vkDestroyDevice(device,nullptr);
        }
        if (messenger && destroy_debug) destroy_debug(instance,messenger,nullptr);
        if (instance) vkDestroyInstance(instance,nullptr);
    }
};
std::vector<std::uint32_t> read_spv(const char* path) {
    std::ifstream in(path,std::ios::binary|std::ios::ate);
    require(static_cast<bool>(in),"open SPIR-V");
    const std::streamoff size=in.tellg();
    require(size>0 && size%4==0 && size<10000000,"SPIR-V size");
    std::vector<std::uint32_t> x(static_cast<std::size_t>(size)/4);
    in.seekg(0);
    in.read(reinterpret_cast<char*>(x.data()),static_cast<std::streamsize>(size));
    require(static_cast<bool>(in) && x[0]==0x07230203u,"SPIR-V header/read");
    return x;
}
void run(const char* path) {
    State s;
    constexpr const char* layer="VK_LAYER_KHRONOS_validation";
    constexpr const char* extension=VK_EXT_DEBUG_UTILS_EXTENSION_NAME;
    std::uint32_t count=0;
    check(vkEnumerateInstanceLayerProperties(&count,nullptr),"layer count");
    std::vector<VkLayerProperties> layers(count);
    check(vkEnumerateInstanceLayerProperties(&count,layers.data()),"layers");
    bool has_layer=false;
    for (const auto& x:layers) has_layer|=std::strcmp(x.layerName,layer)==0;
    require(has_layer,"validation layer unavailable");
    check(vkEnumerateInstanceExtensionProperties(nullptr,&count,nullptr),"extension count");
    std::vector<VkExtensionProperties> extensions(count);
    check(vkEnumerateInstanceExtensionProperties(nullptr,&count,extensions.data()),"extensions");
    bool has_extension=false;
    for (const auto& x:extensions) has_extension|=std::strcmp(x.extensionName,extension)==0;
    require(has_extension,"debug utils unavailable");
    auto debug=init<VkDebugUtilsMessengerCreateInfoEXT>(VK_STRUCTURE_TYPE_DEBUG_UTILS_MESSENGER_CREATE_INFO_EXT);
    debug.messageSeverity=VK_DEBUG_UTILS_MESSAGE_SEVERITY_ERROR_BIT_EXT;
    debug.messageType=VK_DEBUG_UTILS_MESSAGE_TYPE_GENERAL_BIT_EXT |
                      VK_DEBUG_UTILS_MESSAGE_TYPE_VALIDATION_BIT_EXT |
                      VK_DEBUG_UTILS_MESSAGE_TYPE_PERFORMANCE_BIT_EXT;
    debug.pfnUserCallback=debug_report;

    auto app=init<VkApplicationInfo>(VK_STRUCTURE_TYPE_APPLICATION_INFO);
    app.pApplicationName="Math-Machine GEV";
    app.apiVersion=VK_API_VERSION_1_0;
    auto ic=init<VkInstanceCreateInfo>(VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO);
    ic.pApplicationInfo=&app;
    ic.enabledLayerCount=1; ic.ppEnabledLayerNames=&layer;
    ic.enabledExtensionCount=1; ic.ppEnabledExtensionNames=&extension;
    ic.pNext=&debug;
    check(vkCreateInstance(&ic,nullptr,&s.instance),"instance");
    auto create_debug=reinterpret_cast<PFN_vkCreateDebugUtilsMessengerEXT>(
        vkGetInstanceProcAddr(s.instance,"vkCreateDebugUtilsMessengerEXT"));
    s.destroy_debug=reinterpret_cast<PFN_vkDestroyDebugUtilsMessengerEXT>(
        vkGetInstanceProcAddr(s.instance,"vkDestroyDebugUtilsMessengerEXT"));
    require(create_debug && s.destroy_debug,"debug funcs");
    check(create_debug(s.instance,&debug,nullptr,&s.messenger),"messenger");
    check(vkEnumeratePhysicalDevices(s.instance,&count,nullptr),"devices count");
    require(count>0,"no Vulkan device");
    std::vector<VkPhysicalDevice> physicals(count);
    check(vkEnumeratePhysicalDevices(s.instance,&count,physicals.data()),"devices");
    VkPhysicalDevice physical{};
    VkPhysicalDeviceProperties properties{};
    std::uint32_t family=0;
    constexpr std::uint32_t n=257;
    constexpr VkDeviceSize bytes=n*sizeof(std::uint32_t);
    for (auto candidate:physicals) {
        VkPhysicalDeviceProperties props{};
        vkGetPhysicalDeviceProperties(candidate,&props);
        if (props.deviceType!=VK_PHYSICAL_DEVICE_TYPE_CPU ||
            props.limits.maxComputeWorkGroupSize[0]<64 ||
            props.limits.maxComputeWorkGroupInvocations<64 ||
            props.limits.maxComputeWorkGroupCount[0]<5 ||
            props.limits.maxStorageBufferRange<bytes) continue;
        std::uint32_t qn=0;
        vkGetPhysicalDeviceQueueFamilyProperties(candidate,&qn,nullptr);
        std::vector<VkQueueFamilyProperties> families(qn);
        vkGetPhysicalDeviceQueueFamilyProperties(candidate,&qn,families.data());
        for(std::uint32_t i=0;i<qn;++i) {
            if (families[i].queueCount && (families[i].queueFlags&VK_QUEUE_COMPUTE_BIT)) {
                physical=candidate; properties=props; family=i; break;
            }
        }
        if (physical) break;
    }
    require(physical!=VK_NULL_HANDLE,"no CPU Vulkan compute device");
    std::cout << "CPU device: " << properties.deviceName
              << "; apiVersion=" << VK_VERSION_MAJOR(properties.apiVersion)
              << '.' << VK_VERSION_MINOR(properties.apiVersion)
              << '.' << VK_VERSION_PATCH(properties.apiVersion)
              << "; driverVersion=" << properties.driverVersion
              << "; family=" << family << '\n';

    float priority=1.0f;
    auto qci=init<VkDeviceQueueCreateInfo>(VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO);
    qci.queueFamilyIndex=family; qci.queueCount=1; qci.pQueuePriorities=&priority;
    auto dc=init<VkDeviceCreateInfo>(VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO);
    dc.queueCreateInfoCount=1; dc.pQueueCreateInfos=&qci;
    check(vkCreateDevice(physical,&dc,nullptr,&s.device),"device");
    VkQueue queue{}; vkGetDeviceQueue(s.device,family,0,&queue);
    require(queue!=VK_NULL_HANDLE,"queue");
    auto bc=init<VkBufferCreateInfo>(VK_STRUCTURE_TYPE_BUFFER_CREATE_INFO);
    bc.size=bytes; bc.usage=VK_BUFFER_USAGE_STORAGE_BUFFER_BIT;
    bc.sharingMode=VK_SHARING_MODE_EXCLUSIVE;
    check(vkCreateBuffer(s.device,&bc,nullptr,&s.buffer),"buffer");
    VkMemoryRequirements req{}; vkGetBufferMemoryRequirements(s.device,s.buffer,&req);
    VkPhysicalDeviceMemoryProperties mp{}; vkGetPhysicalDeviceMemoryProperties(physical,&mp);
    constexpr VkMemoryPropertyFlags needed=VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT |
                                           VK_MEMORY_PROPERTY_HOST_COHERENT_BIT;
    std::uint32_t mt=mp.memoryTypeCount;
    for (std::uint32_t i=0;i<mp.memoryTypeCount;++i)
        if ((req.memoryTypeBits&(1u<<i)) &&
            (mp.memoryTypes[i].propertyFlags&needed)==needed) {mt=i;break;}
    require(mt<mp.memoryTypeCount,"coherent host memory");
    auto ma=init<VkMemoryAllocateInfo>(VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO);
    ma.allocationSize=req.size; ma.memoryTypeIndex=mt;
    check(vkAllocateMemory(s.device,&ma,nullptr,&s.memory),"allocate");
    check(vkBindBufferMemory(s.device,s.buffer,s.memory,0),"bind");
    check(vkMapMemory(s.device,s.memory,0,bytes,0,&s.mapped),"map");
    std::vector<std::uint32_t> data(n);
    for(std::uint32_t i=0;i<n;++i) data[i]=i;
    std::memcpy(s.mapped,data.data(),static_cast<std::size_t>(bytes));

    VkDescriptorSetLayoutBinding bind{};
    bind.binding=0; bind.descriptorType=VK_DESCRIPTOR_TYPE_STORAGE_BUFFER;
    bind.descriptorCount=1; bind.stageFlags=VK_SHADER_STAGE_COMPUTE_BIT;
    auto sl=init<VkDescriptorSetLayoutCreateInfo>(VK_STRUCTURE_TYPE_DESCRIPTOR_SET_LAYOUT_CREATE_INFO);
    sl.bindingCount=1; sl.pBindings=&bind;
    check(vkCreateDescriptorSetLayout(s.device,&sl,nullptr,&s.set_layout),"set layout");
    VkDescriptorPoolSize ps{}; ps.type=VK_DESCRIPTOR_TYPE_STORAGE_BUFFER; ps.descriptorCount=1;
    auto pc=init<VkDescriptorPoolCreateInfo>(VK_STRUCTURE_TYPE_DESCRIPTOR_POOL_CREATE_INFO);
    pc.maxSets=1; pc.poolSizeCount=1; pc.pPoolSizes=&ps;
    check(vkCreateDescriptorPool(s.device,&pc,nullptr,&s.pool),"pool");
    auto sa=init<VkDescriptorSetAllocateInfo>(VK_STRUCTURE_TYPE_DESCRIPTOR_SET_ALLOCATE_INFO);
    sa.descriptorPool=s.pool; sa.descriptorSetCount=1; sa.pSetLayouts=&s.set_layout;
    VkDescriptorSet ds{};
    check(vkAllocateDescriptorSets(s.device,&sa,&ds),"set");
    VkDescriptorBufferInfo bi{}; bi.buffer=s.buffer; bi.offset=0; bi.range=bytes;
    auto write=init<VkWriteDescriptorSet>(VK_STRUCTURE_TYPE_WRITE_DESCRIPTOR_SET);
    write.dstSet=ds; write.dstBinding=0; write.descriptorCount=1;
    write.descriptorType=VK_DESCRIPTOR_TYPE_STORAGE_BUFFER; write.pBufferInfo=&bi;
    vkUpdateDescriptorSets(s.device,1,&write,0,nullptr);

    auto pl=init<VkPipelineLayoutCreateInfo>(VK_STRUCTURE_TYPE_PIPELINE_LAYOUT_CREATE_INFO);
    pl.setLayoutCount=1; pl.pSetLayouts=&s.set_layout;
    check(vkCreatePipelineLayout(s.device,&pl,nullptr,&s.layout),"pipeline layout");
    auto words=read_spv(path);
    auto sm=init<VkShaderModuleCreateInfo>(VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO);
    sm.codeSize=words.size()*sizeof(std::uint32_t); sm.pCode=words.data();
    check(vkCreateShaderModule(s.device,&sm,nullptr,&s.shader),"shader module");
    auto stage=init<VkPipelineShaderStageCreateInfo>(VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO);
    stage.stage=VK_SHADER_STAGE_COMPUTE_BIT; stage.module=s.shader; stage.pName="main";
    auto cp=init<VkComputePipelineCreateInfo>(VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO);
    cp.stage=stage; cp.layout=s.layout;
    check(vkCreateComputePipelines(s.device,VK_NULL_HANDLE,1,&cp,nullptr,&s.pipeline),"pipeline");

    auto pool=init<VkCommandPoolCreateInfo>(VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO);
    pool.queueFamilyIndex=family;
    check(vkCreateCommandPool(s.device,&pool,nullptr,&s.commands),"command pool");
    auto ca=init<VkCommandBufferAllocateInfo>(VK_STRUCTURE_TYPE_COMMAND_BUFFER_ALLOCATE_INFO);
    ca.commandPool=s.commands; ca.level=VK_COMMAND_BUFFER_LEVEL_PRIMARY; ca.commandBufferCount=1;
    VkCommandBuffer cmd{};
    check(vkAllocateCommandBuffers(s.device,&ca,&cmd),"command buffer");
    auto cb=init<VkCommandBufferBeginInfo>(VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO);
    cb.flags=VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT;
    check(vkBeginCommandBuffer(cmd,&cb),"begin");
    vkCmdBindPipeline(cmd,VK_PIPELINE_BIND_POINT_COMPUTE,s.pipeline);
    vkCmdBindDescriptorSets(cmd,VK_PIPELINE_BIND_POINT_COMPUTE,s.layout,0,1,&ds,0,nullptr);
    vkCmdDispatch(cmd,(n+63)/64,1,1);
    auto barrier=init<VkBufferMemoryBarrier>(VK_STRUCTURE_TYPE_BUFFER_MEMORY_BARRIER);
    barrier.srcAccessMask=VK_ACCESS_SHADER_WRITE_BIT;
    barrier.dstAccessMask=VK_ACCESS_HOST_READ_BIT;
    barrier.srcQueueFamilyIndex=VK_QUEUE_FAMILY_IGNORED;
    barrier.dstQueueFamilyIndex=VK_QUEUE_FAMILY_IGNORED;
    barrier.buffer=s.buffer; barrier.offset=0; barrier.size=bytes;
    vkCmdPipelineBarrier(cmd,VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT,VK_PIPELINE_STAGE_HOST_BIT,
                         0,0,nullptr,1,&barrier,0,nullptr);
    check(vkEndCommandBuffer(cmd),"end");
    auto fc=init<VkFenceCreateInfo>(VK_STRUCTURE_TYPE_FENCE_CREATE_INFO);
    check(vkCreateFence(s.device,&fc,nullptr,&s.fence),"fence");
    auto submit=init<VkSubmitInfo>(VK_STRUCTURE_TYPE_SUBMIT_INFO);
    submit.commandBufferCount=1; submit.pCommandBuffers=&cmd;
    check(vkQueueSubmit(queue,1,&submit,s.fence),"submit");
    check(vkWaitForFences(s.device,1,&s.fence,VK_TRUE,10000000000ULL),"wait");
    std::memcpy(data.data(),s.mapped,static_cast<std::size_t>(bytes));
    for(std::uint32_t i=0;i<n;++i) require(data[i]==3*i+7,"oracle mismatch");
    std::cout << "257 storage-buffer results correct; memoryType=" << mt << '\n';
}
}
int main(int argc,char** argv) {
    try {
        require(argc==2,"pass validated SPIR-V path");
        run(argv[1]);
        require(validation_errors.load()==0,"validation errors");
        std::cout << "validation error count=0; software compute PASS\n";
        return 0;
    } catch(const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
```

Model ini membaca SPIR-V milik fixture yang dibuat oleh runner. File input harus trusted program sendiri, bukan format bebas yang diterima dari jaringan.

## GEV15.04 — Reproduksi dan interpretasi bukti

Runner memasang SDK/headers, GLSL compiler, SPIR-V tools, validation layers dan Mesa software ICD pada CI. Ia memilih manifest Lavapipe eksplisit, bukan hardware default. Untuk setiap shader, compiler menghasilkan biner yang kemudian divalidasi. Host program dikompilasi dan dijalankan dengan file SPIR-V itu.

Bukti menyertakan versi paket/compiler, ID ICD/driver, SHA256 kode, shader dan SPIR-V, command, output dan exit. Bila paket atau layer tidak tersedia, gate gagal: tidak diam-diam menganggap software run lulus.

Model device CPU memberi bukti bahwa jalur Vulkan tertentu bekerja pada implementasi yang disebut. Bukan bukti conformance semua Vulkan driver, WSI, performa hardware, semua kondisi alokasi, atau synchronization kompleks.

Validation error count=0 berarti callback error tidak menerima diagnostic selama jalur ini. Itu melengkapi pemeriksaan hasil 257 angka, tetapi tidak membuktikan tidak adanya segala salah penggunaan.

## GEV15.05 — Dari compute menuju renderer dan driver

Untuk mengubah proyek ini menjadi renderer, kita perlu image resource, color/depth format yang didukung, graphics pipeline vertex/fragment, render target atau dynamic rendering, image layout transitions, dan eventual readback/PRESENT.

Jalur offscreen dapat diuji tanpa swapchain, tetapi memerlukan shader dan pipeline yang benar serta oracle image. Jalur WSI membutuhkan surface/platform, present queue, penanganan resize dan semaphore reuse. Tidak otomatis terbukti oleh compute path.

Untuk Mesa, kita akan meneliti bagaimana loader menemukan ICD, bagaimana SPIR-V menjadi NIR dan backend shader, bagaimana resource, command submission, scheduler dan synchronization berhubungan dengan perangkat. Ini domain berikut, bukan fitur tersembunyi dari contoh ini.

### Latihan

1. Hitung hasil elemen i=127.
2. Hitung jumlah group untuk n=257, local64.
3. Berapa invocation di luar domain?
4. Mengapa shader perlu guard?
5. Apa peran binding layout dan descriptor range?
6. Apakah GLSL yang compile otomatis pipeline valid?
7. Mengapa memory type perlu menggabungkan mask dan flags?
8. Apa alasan memilih HOST_COHERENT?
9. Apakah coherent berarti tak perlu fence?
10. Jelaskan stage/access barrier compute→host.
11. Mengapa callback Validation dan oracle angka berbeda?
12. Apa akibat data race dari invocation menulis slot sama?
13. Mengapa memerlukan Vulkan device CPU?
14. Apa keterbatasan uji software?
15. Apa yang diperlukan untuk offscreen draw?
16. Apa yang dibutuhkan untuk present?
17. Mengapa tidak boleh mengklaim hardware µs dari fixture?
18. Apa yang harus dilakukan saat shader compilation gagal?
19. Apa yang dicatat mengenai versi driver dan SPIR-V?
20. Mengapa memory tidak boleh dibebaskan saat GPU masih mengakses?

### Jawaban

1. 388.
2. 5.
3. 63.
4. Dispatch dibulatkan ke group sehingga harus melindungi indeks ke buffer.
5. Menetapkan interface dan byte range yang diakses shader.
6. Tidak; interface, features, pipeline dan synchronization tetap perlu valid.
7. mask dari resource menentukan tipe kompatibel, flags menentukan sifat yang dibutuhkan.
8. Memudahkan model host mapping tanpa flush/invalidate.
9. Tidak, visibility/completion berbeda.
10. Sumber compute shader write, tujuan host read; wait fence sebelum baca.
11. Validation memeriksa valid usage yang tertangkap, oracle memastikan data benar.
12. Konflik write tanpa aturan synchronization/atomic sesuai kebutuhan.
13. Fixture memilih software ICD agar tidak bergantung GPU fisik.
14. Driver dan workload spesifik, bukan hardware/CTS/WSI.
15. Image, format, attachment, pipeline, shader dan readback/oracle.
16. Surface, swapchain, present support, acquire/submit/present synchronization.
17. Tidak mengukur latency hardware.
18. Gate gagal; simpan tool output dan perbaiki source/target.
19. Versi driver, API, compiler/validator, hash source/binary, command/output.
20. Resource pending harus hidup sampai akses selesai.

### Evaluasi

E1. Tulis oracle untuk n=10 dengan local4. E2. Gambarkan buffer lifecycle dari allocation sampai cleanup. E3. Jelaskan peran shader guard, memory flags, barrier dan fence. E4. Bedakan valid shader, validation pass, hasil oracle dan conformance. E5. Buat peta bukti tambahan untuk offscreen graphics dan WSI.

### Solusi

E1. 3 grup, 12 invocation, 2 invalid; hasil 7,10,13,...,34. E2. Create buffer, query requirement, allocate memory cocok, bind, map/fill, submit, wait barrier/fence, read, unmap, destroy buffer, free memory. E3. Guard menahan indeks, flags memberi host visibility/coherence, barrier memberi dependency compute→host, fence memberi penyelesaian. E4. Shader valid environment, validation checks API yang tertangkap, oracle outcome konkret, conformance membutuhkan test suite dan cakupan lebih luas. E5. Uji offscreen target+pipeline+readback warna yang diharapkan; WSI perlu surface/swapchain/acquire/present/resize dan semaphore lifecycle aktual.

**Kredit:** K54 Vulkan Docs v1.4.372 source actual fundamentals, initialization, devsandqueues, resources, memory, descriptorsets, shaders, pipelines, cmdbuffers, dispatch, synchronization; K55 SPIR-V environment/GLSL compiler. Program, shader, oracle dan latihan orisinal. Pemeriksaan software Vulkan tidak menyatakan kesesuaian perangkat GPU fisik atau rendering production.
