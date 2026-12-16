# 家常小馆 · Claude 灵感点餐菜单

将本目录安装到支持 Agent Skills 的客户端（具体路径依客户端而定），或直接打开 `examples/menu.html`。不需要服务器。

生成：`python scripts/render_menu.py examples/menu.json menu.html`

示例提示：使用 cute-menu-html-v3 skill，为今天的蒸藕夹、丝瓜蒸鸡腿、冬瓜排骨汤、爽口黄瓜生成点餐式菜单。两人份，蒸菜多做一些带饭。输出 HTML。

默认各菜一份，每份用量以菜谱参考人数为准。食材数量按份数合并，不自动按人数改变烹饪时间；插图是示意图。本地保存依赖浏览器对 file:// 的支持。无真实支付或外卖功能。
