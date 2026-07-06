FROM registry.cn-guangzhou.aliyuncs.com/origen/miniconda3

RUN conda tos accept --override-channels --channel defaults && \
    conda config --add channels defaults && \
    conda config --add channels bioconda && \
    conda config --add channels conda-forge && \
    conda create --name myenv -y python=3.9 bioconda::macs2=2.2.9.1 && \
    conda clean -afy  # 清理缓存，减小镜像体积

ENV PATH=/opt/conda/envs/myenv/bin:$PATH
