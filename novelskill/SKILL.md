---
name: noveskills
description: 自动小说写作。触发词：写作，简介写作，请再帮我生成10章非完结的目录和300字的目录内容。
---

# 自动小说写作
根据用户提供的简介生成目录与章节内容，写爽文的小说。


## 可用脚本

| 脚本 | 用途 |
|------|------|
| `scripts/novel-writer.py` | 文件创建与文件夹创建 |



## 执行流程
1. 从用户输入中提取小说简介。
-如果用户没有提供小说简介，就提示用户输入小说简介。
-如果用户提供了小说简介，就继续执行下一步。
2. 生成10章非完结的目录和相应的200字的目录内容，要求目录和目录内容十分关联，写出300字相关的核心情节内容，按“reference.md”原则生成。如果每次生成10章，就再加300字的相关的核心情节内容。生成后10章非完结的目录和300字的目录内容制作novel.txt文件，存放“novel”文件夹中；相关的核心情节内容，制作novelcore.txt文件，存放“novelcore”文件夹中。如果每次生成10章，就再加300字的相关的核心情节内容。
-如果novel文件夹不存在，就创建一个。
-如果novelcore文件夹不存在，就创建一个。
-如果novel.txt文件不存在，就创建一个。
-如果novelcore.txt文件不存在，就创建一个。
-要求目录和目录内容十分关联，写出相关的核心情节内容。
-如果novel.txt文件内容为空，根据用户提供的简介生成目录内容存放novel.txt文件中。
-如果novelcore.txt文件内容为空，就提示用户提供简介，根据简介生成核心情节内容存放novelcore.txt文件中
-如果novel.txt文件超过100章，就把文件中后20章的内容继续存放novel.txt文件中。前80章的内容，就继续存放novelold.txt文件中。
-如果novelcore.txt文件超过100章，就把文件中后20章的内容继续存放novelcore.txt文件中。前80章的内容，就继续存放novelcoreold.txt文件中。
-如果novelold.txt文件不存在，就创建一个。
-如果novelcoreold.txt文件不存在，就创建一个。
-如果请再帮我生成10章非完结的目录和300字的目录内容，就回到第二步。
-如果用户没有提供请再帮我生成10章非完结的目录和300字的目录内容，就继续执行第三步。
3.丰富章节内容，增加背景，环境，心理动作，2000字，逻辑强。根据“nove.txt”文件与“novelcore.txt”文件中相关联和相对应章节的目录和200字的目录内容与核心情节内容，每次生成的内容制作成“第几章novelcontent.txt”文件,另存在“novelcontent”文件夹中。
-根据用户提供的第几章节，就丰富第几章节的内容。
-如果用户没有提供第几章节，就提示用户输入第几章节。
-把生成的内容制作 “第几章novelcontent.txt”文件,每次存放“novelcontent”文件夹中。
-如果novelcontent文件夹不存在，就创建一个。

## 输出
-把生成的文件，包括novel.txt文件，novelcore.txt文件，novelcontent.txt文件，novelold.txt文件，novelcoreold.txt文件，novelcontent文件夹中的所有文件，都输出。
-输出novel.txt文件，novelcore.txt文件，novelcontent.txt文件。
-输出novelold.txt文件，novelcoreold.txt文件。
-输出novelcontent文件夹中的所有文件。
-输出novelold.txt文件，novelcoreold.txt文件。
-输出novelold.txt文件，novelcoreold.txt文件。

## 注意事项

-如果用户没有提供简介，就提示用户输入简介。
-如果用户没有提供第几章节，就提示用户输入第几章节。


