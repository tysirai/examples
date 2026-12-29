# Sample inputs

The inputs that the model pages on [Hugging Face](https://huggingface.co/tysirai) use in their examples, one folder per topic. They are images today; a sample of another modality, such as audio, video or a point cloud, is added with the first published model that reads it. The pages read the files at a fixed tag of this repository (`samples-v1`, or `samples-v2` for a file added later), so a changed set gets a new tag.

1. Only files in the public domain, under CC0 or under CC BY, with the license read on the source page of each file (checked on 2026-12-29).
2. Never a sample of a dataset that a card or a protocol of TysirAI names. These files are for showing how a model is called, they say nothing about its quality.
3. The medical images are examples for software. No output on them is a diagnosis.
4. The Apache License of this repository covers its code, not these files: each one keeps the license below. The use of a file does not mean that its author, NASA or any other agency endorses TysirAI.
5. A voice identifies a person: a recording is added only when the speaker agreed to its publication.

| File | What it shows | Source page | Author | License | Changes |
|---|---|---|---|---|---|
| [`face/portrait.jpg`](face/portrait.jpg) | An official NASA portrait | [Commander Eileen Collins - GPN-2000-001177.jpg](https://commons.wikimedia.org/wiki/File:Commander_Eileen_Collins_-_GPN-2000-001177.jpg) | NASA, Robert Markowitz | public domain (US government work) | resized to 800 x 1000 |
| [`face/face.png`](face/face.png) | The face of `portrait.jpg`, as the age models expect it | [Commander Eileen Collins - GPN-2000-001177.jpg](https://commons.wikimedia.org/wiki/File:Commander_Eileen_Collins_-_GPN-2000-001177.jpg) | NASA, Robert Markowitz | public domain (US government work) | the face found by `tysirai/YuNet-FaceDet@v1` in `portrait.jpg`, aligned on its 5 landmarks to 224 x 224 with a margin of 0.4, the steps of the age protocols |
| [`str/word.png`](str/word.png) | A stop sign, cropped to its word | [A Stop Sign in Lake McClure.jpg](https://commons.wikimedia.org/wiki/File:A_Stop_Sign_in_Lake_McClure.jpg) | ANormalWikiEditor | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | cropped to (770, 850, 1724, 1540), resized to 320 x 231 |
| [`cxr/chest-pa.jpg`](cxr/chest-pa.jpg) | A posteroanterior chest radiograph; also the image for medical visual question answering | [Chest Xray PA 3-8-2010.png](https://commons.wikimedia.org/wiki/File:Chest_Xray_PA_3-8-2010.png) | Stillwaterising | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | resized to 1024 x 830 |
| [`histo/colon.png`](histo/colon.png) | H&E stained colorectal adenocarcinoma | [Colorectal adenocarcinoma, not otherwise specified.jpg](https://commons.wikimedia.org/wiki/File:Colorectal_adenocarcinoma,_not_otherwise_specified.jpg) | Mikael Häggström, M.D. | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | cropped to (661, 640, 885, 864) |
| [`histo/lymph-node.png`](histo/lymph-node.png) | H&E stained lymph node, in the metastasis of a neuroendocrine tumor | [Lymph node metastasis from neuroendocrine tumor.jpg](https://commons.wikimedia.org/wiki/File:Lymph_node_metastasis_from_neuroendocrine_tumor.jpg) | Mikael Häggström, M.D. | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | cropped to (930, 453, 1026, 549) |
| [`retina/normal.jpg`](retina/normal.jpg) | Fundus photograph of a healthy left eye | [Fundus photograph of normal left eye.jpg](https://commons.wikimedia.org/wiki/File:Fundus_photograph_of_normal_left_eye.jpg) | Mikael Häggström | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | resized to 1024 x 1024 |
| [`retina/diabetic-retinopathy.jpg`](retina/diabetic-retinopathy.jpg) | Fundus photograph with proliferative diabetic retinopathy | [Fundus Proliferative retinopathy EDA01.JPG](https://commons.wikimedia.org/wiki/File:Fundus_Proliferative_retinopathy_EDA01.JPG) | National Eye Institute, National Institutes of Health | public domain (US government work) | none |
| [`brain/meningioma.jpg`](brain/meningioma.jpg) | Axial MRI slice with a sphenoid wing meningioma | [Keilbeinflugelmeningeom.jpg](https://commons.wikimedia.org/wiki/File:Keilbeinflugelmeningeom.jpg) | Xunai | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | none |
| [`brain/glioblastoma.jpg`](brain/glioblastoma.jpg) | Axial MRI slice with a glioblastoma and its ring of contrast enhancement | [AFIP-00405558-Glioblastoma-Radiology.jpg](https://commons.wikimedia.org/wiki/File:AFIP-00405558-Glioblastoma-Radiology.jpg) | Armed Forces Institute of Pathology | public domain (US government work) | none |
| [`cifar/cat.jpg`](cifar/cat.jpg) | A cat | [Cat in Piran, Slovenia, 20240504 1600 8594.jpg](https://commons.wikimedia.org/wiki/File:Cat_in_Piran,_Slovenia,_20240504_1600_8594.jpg) | Jakub Hałun | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | cropped to (1500, 0, 4947, 3447), resized to 512 x 512 |
| [`cifar/leopard.jpg`](cifar/leopard.jpg) | An African leopard | [African leopard, Panthera pardus pardus, near Lake Panic, Kruger National Park, South Africa (19448654130).jpg](https://commons.wikimedia.org/wiki/File:African_leopard,_Panthera_pardus_pardus,_near_Lake_Panic,_Kruger_National_Park,_South_Africa_%2819448654130%29.jpg) | Derek Keats | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) | cropped to (960, 0, 4129, 3169), resized to 512 x 512 |

Every file was saved again without the metadata of the original. The crop boxes are (left, upper, right, lower) in pixels of the original, after its EXIF rotation.

## Checksums

SHA-256 of each file here and of the original it was made from:

| File | SHA-256 | SHA-256 of the original |
|---|---|---|
| `face/portrait.jpg` | `50a3551cb47568336a504b2dadaaeec8079518c61d3fd036aa20b595d9fa4dc5` | `752846bd7bc6496b66ee4aebf1799635b676ba15b2c06adb6cf7be6da1eb91bb` |
| `face/face.png` | `fcfef2d5dc4b399e5eeaf5d142d153feb9f6693919352073013c84807f428ddd` | `752846bd7bc6496b66ee4aebf1799635b676ba15b2c06adb6cf7be6da1eb91bb` |
| `str/word.png` | `ef0d4ef56e7137fed28c6ce2c50a9e08ffc300688c23b6a30aff3440ec455f1e` | `683396078d3d28614446dcf7efc9acf4cdc78281eea0ef1d6cea70a4607e08a7` |
| `cxr/chest-pa.jpg` | `a13336ae97b03d4f97cccf73e70561cb4ec9be236210d8b325ec73be1400fa0a` | `a43431b089a6dfab031c10eceef6c821e4f326913bf9015f73f4a1f0446d2be1` |
| `histo/colon.png` | `10c85f5db4355c6f747ebd8ad6e44765fbec7486c55d1e61de595f43c86dcee4` | `7ba193d770aadaf878e5b0c119acc76ecbdee5aadb078aa8ba2eeb9de08cdd95` |
| `histo/lymph-node.png` | `b6117f470b0a771d5e9358a49f86ce54323b89e31d8fd2386dc6fd941761f78c` | `16ace5125a2f3e2443b814f60f892413fb3d09120a17ef6b329fcc03871b1fae` |
| `retina/normal.jpg` | `8292c49b3647a68788bcc907cfadf98a90378ddd0cdf2607246cba58f7634d13` | `38a07f36f27f095e818aea7b96d34202c05176d30253c66733f2e00379e9e0e6` |
| `retina/diabetic-retinopathy.jpg` | `9d92424c5baa11015f55df1e8bbaa52c2515943805798af842e2cbbe3a618ac5` | `992cc2513810812621c0315cd71c37e788f6e9233b26d319306993b1c1041d03` |
| `brain/meningioma.jpg` | `b46a654de47e59c79b3bf3b9440de1d323e19700c694e6531bb5214a23f3d14a` | `a2763043f5c6c66ee4e6883bdf1d32f1eaeb80aac44e87de0ee13a31527ee009` |
| `brain/glioblastoma.jpg` | `149b332d3fa746fb7ac8c91f6bef13ff3cceea279216194c60a648129d4c9de7` | `b0e7ae59ebed84825a132ba2aa95bd0bab998357a62ccc8a5314e4fdb3a4e56d` |
| `cifar/cat.jpg` | `ba492b86ebdf5e98075f29eb41f68962a181198055879ecce1cfad48c28781c7` | `946817010a402565afc0b76ccef81e05f95ffb5fc5bb41df581d5dc06ef75a8a` |
| `cifar/leopard.jpg` | `7fb159019f85516ea3d7e360faf3f514b1146f7a8803d2e5b97025afd38644b8` | `c536615199d791862232c6e6166828297bebebe6818cf25923879609d3c2a99b` |
