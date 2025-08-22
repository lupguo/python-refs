FROM python:3.13-slim

# 1. 安装 Pandoc 和 LaTeX
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
		    iproute2 net-tools sysstat iproute2 procps \
        pandoc \
        texlive-latex-base \
        texlive-xetex \
        texlive-fonts-recommended && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# 2. 设置工作目录
WORKDIR /app

# 3. 创建 Python 虚拟环境
# 推荐将虚拟环境创建在 /opt/venv 或 /usr/local/venv 等非 /app 目录下，
# 这样可以避免在 COPY . . 时不小心覆盖或干扰虚拟环境文件。
# 这里我们创建在 /opt/venv
ENV VIRTUAL_ENV=/opt/venv
RUN python -m venv $VIRTUAL_ENV

# 4. 激活虚拟环境并安装 Python 依赖
# 激活虚拟环境，然后使用虚拟环境中的 pip 安装依赖
# 注意：这里不再需要 --no-cache-dir，因为虚拟环境本身就是隔离的
# 并且 pip 警告会消失，因为它不再是安装到系统路径
COPY requirements.txt .
RUN . $VIRTUAL_ENV/bin/activate && \
    pip install -r requirements.txt

# 5. 复制应用程序代码
COPY . .

# 6. 定义容器启动命令
# 确保在 CMD 中也激活虚拟环境，或者直接使用虚拟环境中的 python 解释器
CMD ["/opt/venv/bin/python", "server.py"]
