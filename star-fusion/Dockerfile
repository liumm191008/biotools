FROM registry.cn-guangzhou.aliyuncs.com/origen/star-fusion

RUN conda tos accept --override-channels --channel defaults && \
    conda config --add channels defaults && \
    conda config --add channels bioconda && \
    conda config --add channels conda-forge && \
    conda install -y micknudsen::ctat-genome-lib-builder && \
    conda clean -afy  # 清理缓存，减小镜像体积
