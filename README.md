# dev_mode

个人练习与技术验证项目的代码库，每个子目录是一个独立、可单独运行的小项目。

## 项目列表

| 目录 | 说明 |
| --- | --- |
| [gkmall-spider](./gkmall-spider) | 抓取工控商城（gongkongmall）型号列表并导出 Excel |

## 目录结构

```
dev_mode/
├── README.md
├── .gitignore
└── gkmall-spider/
    ├── main.py
    ├── requirements.txt
    └── README.md
```

## 新增项目约定

1. 在根目录新建以功能命名的 kebab-case 文件夹，例如 `pdf-batch-tool/`。
2. 入口脚本统一命名为 `main.py`。
3. 依赖写在自己目录下的 `requirements.txt`，不要混到其他项目。
4. 在根 README 的项目列表里补一行说明。

## 运行单个项目

```bash
cd gkmall-spider
pip install -r requirements.txt
python main.py
```
