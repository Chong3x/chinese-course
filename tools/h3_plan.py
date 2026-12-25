# HSK 3 按字排课：20 课，每课约 14 个新字
import csv, re, json, sys
R='/home/claude/hsk30repo/corpus/syllabus2025/'
C={r['character']:int(r['level']) for r in csv.DictReader(open(R+'syllabus2025_chars.tsv'),delimiter='\t')}
W={r['word']:r for r in csv.DictReader(open(R+'syllabus2025_words.tsv'),delimiter='\t') if r['level']=='3'}
known={c for c,l in C.items() if l<=2}
T = [
("新年的打算", "新年 放假 假期 节日 过节 礼物 蛋糕 打算 决定 习惯 努力 成绩 复习 练习 晚会 一定 先 然后 新闻 年级"),
("锻炼身体", "锻炼 坚持 提高 水平 参加 完成 比赛 体育 体育馆 运动会 运动员 网球 羽毛球 球场 得分 健康 应该 如果"),
("我的学校", "学期 班级 校园 校长 数学 历史 课本 课文 笔记 笔记本 铅笔 黑板 作业 放学 迟到 初中 女生 男生 认真 留学 留学生"),
("在图书馆", "图书馆 词典 字典 句 句子 页 讲 记 简单 难题 回答 明白 清楚 懂得 借 安静 选择 选 查 遍 段"),
("搬家", "房子 屋子 搬家 搬 小区 邻居 楼梯 电梯 层 沙发 空调 冰箱 洗衣机 灯 打扫 干净 脏 扫 刷 箱子 放 关"),
("好吃的", "尝 甜 饱 饿 渴 碗 盘子 筷子 勺子 菜单 外卖 饮料 矿泉水 啤酒 酒 糖 鸡 牛 羊 西瓜 香蕉 新鲜 冰激凌 瓶子 方便面"),
("买衣服", "上衣 衬衫 裙子 短裤 鞋 大衣 雨衣 黄色 蓝 换 合适 大小 短 双 一共 信用卡 银行 银行卡 卡 毛 收 便宜"),
("怎么走", "地图 方向 东 南 西 北 东北 东南 西北 西南 东方 西方 北方 南方 路口 路边 马路 红绿灯 街 附近 中间 向"),
("坐车和坐飞机", "司机 汽车 辆 船 高铁 出发 起飞 晚点 检票 行李 护照 自行车 骑 方便 离开 经过 到处 以外"),
("四季和天气", "四季 季节 春天 夏天 秋天 冬天 太阳 月亮 风 刮 凉快 冰 树 草 草地 花园 开花 海 河 山 伞"),
("看病", "感冒 发烧 头发 嘴 牙 牙刷 耳朵 脸 脚 腿 病人 住院 出院 检查 注意 小心 害怕 怕 瘦 胖 公斤 斤 身高 矮"),
("我的工作", "办公室 会议 开会 经理 同事 工作日 服务 员 邮件 邮箱 网站 请客 要求 信 封 报纸 加 干 同意 请假 休假"),
("去旅游", "游客 宾馆 拍照 照片 照相 相机 照 公园 动物园 动物 大熊猫 马 世界 城市 国家 外地 地方 地点 文化 爬"),
("我的心情", "开心 生气 哭 难过 担心 着急 急 放心 满意 奇怪 热情 喜爱 感到 心里 心 哭 笑 难看 难听 可爱 声音 声"),
("朋友见面", "欢迎 做客 客人 见面 遇到 遇见 聊天儿 聊 结婚 爱人 夫妻 姐妹 叔叔 阿姨 老人 年轻 大人 女人 男人 名人 关心 照顾"),
("电器和手机", "关机 开机 号码 电子书 耳机 游戏 发 收到 电 关注 有用 常用 新 旧 了解 有关 关于 关系"),
("想办法", "办法 解决 方法 怎么办 帮助 需要 重要 根据 影响 变化 变成 变 发生 发现 突然 终于 机会 得到 受到 受"),
("我的爱好", "兴趣 感兴趣 音乐 表演 节目 画家 唱 跳 故事 电影? 跳舞? 舞 网球? 养 喜爱"),
("环境", "环境 安全 生活 平时 发展 世界 草 树 水 纸 用 种 收 放 重 工作"),
("我的变化", "以前 以后 以为 后来 最近 最后 最好 刚 刚刚 刚才 前天 前年 后天 后年 不久 好久 久 一直 直到 终于"),
]
words=list(W)
MOVE = {'新闻':16,'年级':3,'成绩':3,'如果':17,'羽毛球':18,'体育':3,'体育馆':3,
        '安静':19,'清楚':17,'选择':17,'选':17,'冰箱':16,'洗衣机':16,'空调':16,'灯':16,
        '啤酒':15,'饮料':15,'矿泉水':15,'瓶子':15,'冰激凌':15,
        '信用卡':12,'银行':12,'银行卡':12,'卡':12,
        '瘦':20,'胖':20,'公斤':20,'斤':20,'矮':20,'身高':20}
assign={w:i-1 for w,i in MOVE.items()}
for i,(t,ws) in enumerate(T):
    for w in ws.split():
        w=w.rstrip('?')
        if w in W and w not in assign: assign[w]=i
unas=[w for w in words if w not in assign]
print('assigned',len(assign),'unassigned',len(unas))
print(' '.join(unas))

def newchars(w): return [c for c in w if c not in known and '\u4e00'<=c<='\u9fff']
def compute(assign):
    intro={}
    for i in range(len(T)):
        for w in [w for w in words if assign.get(w)==i]:
            for c in newchars(w): intro.setdefault(c,i)
    return intro
# 先把剩下的词放进去
intro=compute(assign)
for w in unas:
    nc=newchars(w)
    if nc and all(c in intro for c in nc):
        assign[w]=max(intro[c] for c in nc)
for w in unas:
    if w in assign: continue
    cnt=[sum(1 for x in assign.values() if x==i) for i in range(len(T))]
    chars=[sum(1 for c,i2 in compute(assign).items() if i2==i) for i in range(len(T))]
    score=[((chars[i] + len(newchars(w))) if newchars(w) else cnt[i], cnt[i], i) for i in range(len(T))]
    assign[w]=min(score)[2]
intro=compute(assign)
for i,(t,_) in enumerate(T):
    ws=[w for w in words if assign[w]==i]
    nc=[c for c,k in intro.items() if k==i]
    print(f'{i+1:2d} {t:6s} 词{len(ws):3d} 新字{len(nc):3d} {"".join(nc)}')

if '-v' in sys.argv:
    for i,(t,_) in enumerate(T):
        ws=[w for w in words if assign[w]==i]
        print(i+1, t, ' '.join(ws))
json.dump({'titles':[t for t,_ in T],'assign':assign,'intro':intro}, open('/home/claude/gen/h3_plan.json','w'), ensure_ascii=False)
