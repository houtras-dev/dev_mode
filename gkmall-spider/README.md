# gkmall-spider

抓取工控商城（gongkongmall）指定分类下的型号列表，字段包含品牌、订货号、型号、规格，结果导出为同目录下的 `gkmall.xlsx`。

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
python main.py
```

## 使用前必读

接口依赖登录态，运行前需要填入自己的 Cookie：

1. 浏览器打开 https://www.gongkongmall.com ，登录后进入任意型号列表页。
2. 开发者工具 → Network → 找到 `page-query-model-info` 请求 → Request Headers → `Cookie`。
3. 把内容填入 [main.py](./main.py) 中 `cookies` 对应的键值（值为空字符串的项）。

Cookie 属于个人凭证，不要提交到仓库。

## 抓取范围

由 `payload` 控制：

| 参数 | 含义 |
| --- | --- |
| `categoryId` | 分类 ID |
| `sequenceId` | 排序方式 |
| `pageIndex` | 页码 |
| `pageSize` | 每页条数 |

## 输出

`gkmall.xlsx`，列：品牌、订货号、型号、规格。该文件已在 `.gitignore` 中忽略。
