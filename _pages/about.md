---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

I am currently a Ph.D. candidate in the Individualized Interdisciplinary Program at **The Hong Kong University of Science and Technology (HKUST)**, advised by [Prof. Anyi Rao](https://anyirao.com/) and [Prof. Huamin Qu](http://www.huamin.org/index.htm). I received my B.Eng. and M.Eng. degrees from **Beihang University (BUAA)**, where I was advised by [Prof. Si Liu](https://colalab.net/team/). <a href='https://scholar.google.com/citations?user=yQ0CXqUAAAAJ'><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fcdn.jsdelivr.net%2Fgh%2Frefkxh%2Frefkxh.github.io@google-scholar-stats%2Fgs_data_shieldsio.json&logo=Google%20Scholar&labelColor=f6f6f6&color=9cf&style=flat&label=citations"></a>

I was fortunate to have interned at several leading tech companies, including **Tencent**, **Alibaba Group**, **Baidu Inc.**, and **Meituan**, where I gained valuable industry experience and insights into real-world applications of computer vision and generative models.

My current research interest includes interactive videos, visual content generation and editing, visual creativity, and storytelling. I am passionate about achieving an immersive visual experience for users through interactive videos and exploring how to leverage advanced generative models to enhance human creativity and storytelling through visual media.

# 🔥 News

- *Dec. 2026*: Excited to introduce [SolarWM-Lite](https://junchao-cs.github.io/SolarWM-Web/), a real-time interactive world model with **synchronized stereo audio**, **text-triggered events**, and **scene memory**, trained on less than 5% of SolarWM’s data!
- *Dec. 2026*: &nbsp;🎉🎉 [SPAD](https://refkxh.github.io/SPAD_Webpage/) and [Mask Forcing](https://alicezrzhao.github.io/mask_forcing/) are accepted by ICLR 2027!
- *Nov. 2026*: Excited to introduce [Zoooo-WM](https://research.zoooo.ai/Zoooo-WM), a step toward **social world models** built around three key capabilities: long-horizon social evolution, explicit state control, and multi-agent interaction.
- *Nov. 2026*: We release [SolarWM-H3 Memory](https://solarx-team.github.io/SolarWM-H3-Memory/), improving long-term scene consistency and preserving visual details across revisits.
- *Oct. 2026*: We release [SolarWM-H3 Realtime](https://solarx-team.github.io/SolarWM-H3-Realtime/), enabling low-latency interactive video generation from an image and a prompt, with real-time camera control.
- *Sept. 2026*: Excited to introduce [SolarWM](https://junchao-cs.github.io/SolarWM-Web/v1/index.html), a **fully open** foundation for building interactive video world models **from data preparation through long-horizon inference**!
- *Aug. 2026*: &nbsp;🎉🎉 [Video-MME-Logical](https://mrakas.github.io/video-mme-logical/) is accepted by EMNLP 2026 Findings!
- *July 2026*: &nbsp;🎉🎉 [ShotVerse](https://shotverse.github.io/) is accepted by SIGGRAPH Asia 2026!
- *June 2026*: &nbsp;🎉🎉 [FlexComposer](https://franklinz233.github.io/projects/flexcomposer/) and [MagicPrompt](http://arxiv.org/abs/2607.14595) are accepted by ECCV 2026!
- *Mar. 2026*: &nbsp;🎉🎉 [UniVidX](https://houyuanchen111.github.io/UniVidX.github.io/) is accepted by SIGGRAPH 2026 as an **ACM TOG Journal Track** paper!
- *Feb. 2026*: &nbsp;🎉🎉 [BiCo](https://refkxh.github.io/BiCo_Webpage/) is accepted as **Highlight** by CVPR 2026!
- *Jan. 2026*: &nbsp;🎉🎉 [SesaHand](https://alicezrzhao.github.io/sesahand) is accepted by ICLR 2026!
<!-- - *Dec. 2025*: Excited to introduce [BiCo](https://refkxh.github.io/BiCo_Webpage/) that enables flexible concept composition from images and videos! -->

# 📝 Selected Papers

*: equal contribution, †: corresponding author

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report</div><img src='images/solarwm_lite.gif' alt="SolarWM-Lite demo with a penguin on a waterslide, a dragon, a phoenix, and a whale" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[SolarWM-Lite: Less Is More for Interactive World Models](https://arxiv.org/abs/2612.39765)

Junchao Huang, Shengju Qian, Zixin Zhang, Zhuoran Zhao, Guian Fang, Dongyue Lu, Xinye Li, Yue Su, **Xianghao Kong**, Yihua Du, Zhuotao Tian, Xinting Hu, Shaoshuai Shi, Xin Wang, Li Jiang

[**Project**](https://junchao-cs.github.io/SolarWM-Web/) | [**Code**](https://github.com/Junchao-cs/SolarWM) | [**Checkpoints**](https://huggingface.co/junchaoh-cs/SolarWM-Lite-H3-33B) | [**Dataset**](https://huggingface.co/datasets/junchaoh-cs/SolarWM-Lite-Data)
<!-- <strong><span class='show_paper_citations' data=''></span></strong> -->

- Trained on less than 5% of SolarWM’s data, SolarWM-Lite generates video with **synchronized stereo audio** in real time as you steer the camera. Lightweight LoRA adapters enable **text-triggered events** and **scene memory** without re-distillation.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2027</div><img src='images/spad.gif' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Eliminating Context and Timestep Redundancy from Autoregressive Video Diffusion](https://openreview.net/pdf?id=2b0M6Vi88P)

**Xianghao Kong**, Shengju Qian, Zhuoran Zhao, Songchun Zhang, Junchao Huang, Songlin Yang, Xin Wang, Anyi Rao

[**Project**](https://refkxh.github.io/SPAD_Webpage/) | [**Code**](https://github.com/refkxh/SPAD) | [**Checkpoints**](https://huggingface.co/refkxh/SPAD)
<!-- <strong><span class='show_paper_citations' data=''></span></strong> -->

- SPAD eliminates context and timestep redundancy in few-step autoregressive video diffusion via a fixed weak-temporal layer mask and confidence-guided adaptive denoising, accelerating both training and inference while improving generation quality.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report</div><img src='images/Zoooo_WM_Teaser.jpg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Toward Social World Models: Emergent Stories and Playable Cinematic Worlds](https://arxiv.org/abs/2611.35062)

Zoooo Team

[**Project**](https://research.zoooo.ai/Zoooo-WM)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:7PzlFSSx8tAC'></span></strong> -->

- Zoooo-WM is a **social world model** that connects persistent social simulation, narrative discovery, and explicit world control.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report</div><img src='images/solarwm.gif' alt="SolarWM camera control demo" loading="lazy" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models](https://arxiv.org/abs/2609.02886)

Junchao Huang, Guian Fang, Shengju Qian, **Xianghao Kong**, Zhuoran Zhao, Wei Huang, Yihua Du, Zixin Zhang, Justin Cui, Yuchao Gu, Yukang Chen, Xinting Hu, Tianyu He, Shaoshuai Shi, Zhuotao Tian, Xin Wang, Mike Zheng Shou, Li Jiang

[**Project**](https://junchao-cs.github.io/SolarWM-Web/v1/index.html) | [**Code**](https://github.com/Junchao-cs/SolarWM) | [**Checkpoints**](https://huggingface.co/collections/junchaoh-cs/solarwm) | [**Dataset**](https://huggingface.co/datasets/junchaoh-cs/SolarWM-Data) | [**Realtime**](https://solarx-team.github.io/SolarWM-H3-Realtime/) | [**Memory**](https://solarx-team.github.io/SolarWM-H3-Memory)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:4TOpqqG69KYC'></span></strong> -->

- SolarWM is a **fully open and unified** interactive video world-model foundation comprising a reconfigurable multi-source data infrastructure and a scalable backbone-native adaptation framework.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2026 (Highlight)</div><img src='images/bico.gif' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Composing Concepts from Images and Videos via Concept-prompt Binding](https://openaccess.thecvf.com/content/CVPR2026/html/Kong_Composing_Concepts_from_Images_and_Videos_via_Concept-prompt_Binding_CVPR_2026_paper.html)

**Xianghao Kong**, Zeyu Zhang, Yuwei Guo, Zhuoran Zhao, Songchun Zhang, Anyi Rao

[**Project**](https://refkxh.github.io/BiCo_Webpage/) | [**Code**](https://github.com/refkxh/bico)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:LkGwnXOMwfcC'></span></strong> -->

- Bind & Compose (BiCo) is a one-shot method that enables flexible visual concept composition by binding visual concepts with the corresponding prompt tokens and composing the target prompt with bound tokens from various sources.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">arXiv Preprint</div><img src='images/ifv2v.gif' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Taming Flow-based I2V Models for Creative Video Editing](https://arxiv.org/abs/2509.21917)

**Xianghao Kong**, Hansheng Chen, Yuwei Guo, Lvmin Zhang, Gordon Wetzstein, Maneesh Agrawala, Anyi Rao

<!-- [**Code**](https://github.com/refkxh/C-Instructor) -->
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:_FxGoFyzp5QC'></span></strong> -->

- IF-V2V is an Inversion-Free method that can adapt off-the-shelf flow-matching-based I2V models for video editing without significant computational overhead.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPRW 2026</div><img src='images/profashion.gif' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[ProFashion: Prototype-guided Fashion Video Generation with Multiple Reference Images](https://openaccess.thecvf.com/content/CVPR2026W/CVEU/html/Kong_ProFashion_Prototype-guided_Fashion_Video_Generation_with_Multiple_Reference_Images_CVPRW_2026_paper.html)

**Xianghao Kong**, Qiaosong Qi, Yuanbin Wang, Biaolong Chen, Aixi Zhang<sup>†</sup>, Anyi Rao<sup>†</sup>

<!-- [**Code**](https://github.com/refkxh/C-Instructor) -->
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:WF5omc3nYNoC'></span></strong> -->

- ProFashion is a prototype-guided fashion video generation framework leveraging multiple reference images and human keypoint motion flow to achieve improved view consistency and temporal coherence.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/cinstructor.jpg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Controllable Navigation Instruction Generation with Chain of Thought Prompting](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/04155.pdf)

**Xianghao Kong**<sup>*</sup>, Jinyu Chen<sup>*</sup>, Wenguan Wang<sup>†</sup>, Hang Su, Xiaolin Hu, Yi Yang, Si Liu<sup>†</sup>

[**Code**](https://github.com/refkxh/C-Instructor)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:zYLM7Y9cAGgC'></span></strong> -->

- C-Instructor is a method that utilizes the chain-of-thought-style prompt for style-controllable and content-controllable instruction generation.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ACM MM 2023</div><img src='images/dusa.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[DUSA: Decoupled Unsupervised Sim2Real Adaptation for Vehicle-to-Everything Collaborative Perception](https://dl.acm.org/doi/10.1145/3581783.3611948)

**Xianghao Kong**, Wentao Jiang, Jinrang Jia, Yifeng Shi<sup>†</sup>, Runsheng Xu, Si Liu

[**Code**](https://github.com/refkxh/DUSA)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:d1gkVwhDpl0C'></span></strong> -->

- DUSA decouples the V2X collaborative sim2real domain adaptation problem into two sub-problems: sim2real adaptation and inter-agent adaptation.

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2022 (Oral)</div><img src='images/3dsps.jpg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[3D-SPS: Single-Stage 3D Visual Grounding via Referred Point Progressive Selection](https://openaccess.thecvf.com/content/CVPR2022/html/Luo_3D-SPS_Single-Stage_3D_Visual_Grounding_via_Referred_Point_Progressive_Selection_CVPR_2022_paper.html)

Junyu Luo<sup>*</sup>, Jiahui Fu<sup>*</sup>, **Xianghao Kong**, Chen Gao<sup>†</sup>, Haibing Ren, Hao Shen, Huaxia Xia, Si Liu

[**Code**](https://github.com/fjhzhixi/3D-SPS)
<!-- <strong><span class='show_paper_citations' data='yQ0CXqUAAAAJ:u5HHmVD_uO8C'></span></strong> -->

- 3D-SPS bridges the gap between detection and matching in the 3D visual grounding task and localizes the target in a single stage.

</div>
</div>

- [Mask Forcing: Improving Autoregressive Video Diffusion Distillation via Dual-Noise Masking Rollout](https://alicezrzhao.github.io/mask_forcing/), Zhuoran Zhao, Shengju Qian, Tongtong Liang, **Xianghao Kong**, Songchun Zhang, Junchao Huang, Guian Fang, Xin Wang, Pan Hui, Anyi Rao, **ICLR 2027**
- [Video-MME-Logical: A Controlled Diagnostic Benchmark for Video Temporal-Logical Reasoning](https://mrakas.github.io/video-mme-logical/), Hohin Kwan<sup>*</sup>, Hongyu Li<sup>*</sup>, Renrui Zhang, Manyuan Zhang, **Xianghao Kong**, Anyi Rao, Jiahao Xie<sup>†</sup>, Si Liu, **EMNLP 2026** (Findings)
- [ShotVerse: Advancing Cinematic Camera Control for Text-Driven Multi-Shot Video Creation](https://shotverse.github.io/), Songlin Yang<sup>*</sup>, Zhe Wang<sup>*</sup>, Xuyi Yang<sup>*</sup>, Songchun Zhang, **Xianghao Kong**, Taiyi Wu, Xiaotong Zhao, Ran Zhang, Alan Zhao, Anyi Rao, **SIGGRAPH Asia 2026**
- [FlexComposer: Unified Video Compositing from Images to Dynamic Footage with Flexible Trajectory Control](https://franklinz233.github.io/projects/flexcomposer/), Songchun Zhang, Sitong Guo, **Xianghao Kong**, Pengwei Liu, Yuwei Guo, Lvmin Zhang, Anyi Rao, **ECCV 2026**
- [MagicPrompt: Ultra-Lightweight Prompt Tuning for Video Generation](http://arxiv.org/abs/2607.14595), Yinhan Zhang<sup>*</sup>, Dingwei Tan<sup>*</sup>, **Xianghao Kong**, Yue Ma, Yeying Jin<sup>†</sup>, Anyi Rao<sup>†</sup>, **ECCV 2026**
- [UniVidX: A Unified Multimodal Framework for Versatile Video Generation via Diffusion Priors](https://houyuanchen111.github.io/UniVidX.github.io/), Houyuan Chen, Hong Li, **Xianghao Kong**, Tianrui Zhu, Shaocong Xu, Weiqing Xiao, Yuwei Guo, Chongjie Ye, Lvmin Zhang, Hao Zhao, Anyi Rao, **SIGGRAPH 2026 (Journal Track)**
- [SesaHand: Enhancing 3D Hand Reconstruction via Controllable Generation with Semantic and Structural Alignment](https://openreview.net/pdf?id=sKMgGQQy7g), Zhuoran Zhao, **Xianghao Kong**, Linlin Yang, Zheng Wei, Pan Hui, Anyi Rao, **ICLR 2026**

# 👨‍🎓 Educations

- *Sept. 2025 - Present*, **Ph.D. Student in Individualized Interdisciplinary Program, The Hong Kong University of Science and Technology (HKUST)**
  - Current Research Directions: Interactive Videos, Visual Content Generation and Editing, Visual Creativity
  - Supervisors: [Prof. Anyi Rao](https://anyirao.com/), [Prof. Huamin Qu](http://www.huamin.org/index.htm)
- *Sept. 2022 - Jan. 2025*, **M.Eng. in Computer Science and Technology, Beihang University (BUAA)**
  - Main Research Directions: Visual Content Generation, Vision & Language, Collaborative Perception
  - Supervisor: [Prof. Si Liu](https://colalab.net/team/)
  - Standardized Tests: TOEFL 114 / 120, GRE 332 / 340
- *Sept. 2018 - June 2022*, **B.Eng. in Computer Science and Technology, Beihang University (BUAA)**
  - Comprehensive Performance Ranking: 1st / 193

# 💻 Internships

- *Feb. 2026 - Present*, LightSpeed Studios, Tencent
- *June 2024 - Nov. 2024*, Taobao & Tmall Group, Alibaba Group
- *Nov. 2022 - July 2023*, Baidu Inc.
- *July 2022 - Nov. 2022*, Alibaba Group
- *July 2021 - July 2022*, Meituan

# 🎖 Achievements

- Hong Kong PhD Fellowship (HKPFS)
- National Scholarship of China (both undergraduate and postgraduate levels)
- Samsung Scholarship, and many university-level and school-level scholarships
- Outstanding Graduate of Beijing
- Merit Student of Beihang University, Outstanding Student of Beihang University

<span class='anchor' id='academic-services'></span>

# 🕴️ Academic Services

- Organizer of the 7th [CVEU Workshop](https://cveu.github.io/) at SIGGRAPH 2025
- Conference Reviewer for CVPR, ECCV, NeurIPS, ICLR, SIGGRAPH Asia, AAAI, ACM MM, Pacific Graphics, BMVC, and ICME

# 💬 Invited Talks

- *Nov. 2026*, From Controllable Creation to Interactive Worlds: Efficient Video Generation and World Models, **AI Time**.  \| [\[Introduction (Chinese)\]](https://mp.weixin.qq.com/s/PEAkN6nrEA9qfPKlyUSlXQ)

<!-- - *2021.03*, Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet.  \| [\[video\]](https://github.com/) -->
