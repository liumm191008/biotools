FROM registry.cn-guangzhou.aliyuncs.com/origen/miniconda3

RUN conda tos accept --override-channels --channel defaults && \
    conda config --add channels defaults && \
    conda config --add channels bioconda && \
    conda config --add channels conda-forge && \
    conda install -y bioconda::picard conda-forge::r && \
    conda clean -afy  # 清理缓存，减小镜像体积
