import math
import os
import struct
import zlib
from pathlib import Path


TITLE = "Paw Print"
SIZE = 1024
SCALE = 2 * SIZE / 800
WIDTH = SIZE * 2
canvas = [bytearray(WIDTH * 3) for row in range(WIDTH)]
ink = "432332"
cream = "fff1cb"
white = "fffbee"
gold = "ffc35b"


def paint(color, points):
    edges = {}
    for (left, top), (right, bottom) in zip(points, points[1:] + points[:1]):
        if top > bottom:
            left, top, right, bottom = right, bottom, left, top
        start = max(0, math.ceil(top * SCALE - .5))
        stop = min(WIDTH, math.ceil(bottom * SCALE - .5))
        if start >= stop:
            continue
        slope = (right - left) / (bottom - top)
        origin = left * SCALE + (.5 - top * SCALE) * slope + .5
        for row in range(start, stop):
            edges.setdefault(row, []).append(int(origin + row * slope))
    if not edges:
        return
    colors = [bytes.fromhex(value) for value in color.split()]
    low, high = min(edges), max(edges)
    pixel = colors[0]
    for row, spans in edges.items():
        if len(colors) > 1:
            ratio = (row - low) / max(1, high - low)
            pixel = bytes(round(first + ratio * (last - first)) for first, last in zip(*colors))
        spans.sort()
        for start, stop in zip(spans[::2], spans[1::2]):
            start, stop = max(0, start), min(WIDTH, stop)
            if start < stop:
                canvas[row][start*3:stop*3] = pixel * (stop - start)


def shape(color, *nodes):
    points = []
    for node in nodes:
        if len(node) == 2:
            points.append(node)
        else:
            start, top = points[-1]
            first, upper, second, lower, end, bottom = node
            for step in range(1, 33):
                part = step / 32
                rest = 1 - part
                points.append((rest**3*start + 3*rest**2*part*first + 3*rest*part**2*second + part**3*end,
                               rest**3*top + 3*rest**2*part*upper + 3*rest*part**2*lower + part**3*bottom))
    paint(color, points)


def oval(color, center, height, wide, tall, tilt=0):
    points = []
    for step in range(128):
        angle = step * math.pi / 64
        across, down = wide * math.cos(angle), tall * math.sin(angle)
        points.append((center + across*math.cos(tilt) - down*math.sin(tilt),
                       height + across*math.sin(tilt) + down*math.cos(tilt)))
    paint(color, points)


def box(color, left, top, right, bottom):
    shape(color, (left, top), (right, top), (right, bottom), (left, bottom))


def cafe():
    box("66343a c97543", 0, 0, 800, 800)
    box("ffb552 fff1ad", 0, 0, 252, 506)
    oval("ffdf87 fff3ba", 34, 184, 152, 170)
    for position in (40, 217):
        box("c26036", position, 0, position+14, 500)
        box("ffdb7a", position+14, 0, position+19, 500)
    box("da793a", 0, 155, 248, 167)
    box("8c4030", 240, 0, 261, 500)
    for level in (166, 324):
        box("502934", 595, level, 800, level+25)
        box("da8646", 595, level, 800, level+7)
        for center in (658, 750):
            for top in (level-46, level-87):
                oval("ebac68", center+32, top+17, 18, 15)
                oval("854135", center+33, top+17, 11, 9)
                shape("ffe1a1 cc7846", (center-32,top), (center+32,top), (center+32,top+59,center-32,top+59,center-32,top))
                oval("fff0b5",center,top,32,4)
    box("59303a", 0, 470, 800, 610)
    box("e18b4d", 0, 474, 800, 485)
    box("542431", 114, 0, 121, 58)
    oval("fff9ac", 118, 112, 32, 32)
    shape("346061 183540", (33,113), (43,87,72,57,98,55), (103,37), (132,37), (138,55), (164,57,194,85,203,113))
    oval("ffc25a",118,113,86,8)
    oval("fffacb",118,117,31,10)
    for center, top, radius in [(15,289,13),(86,215,20),(188,267,9),(711,42,11),(783,372,17),(49,190,6),(152,246,5)]:
        oval("ffe69d",center,top,radius,radius)


def uniform():
    shape(ink,(91,621),(103,478,234,429,361,401),(563,361),(732,351,805,494,791,629))
    shape("fff5cd e6a268",(105,612),(128,480,218,448,370,411),(562,373),(709,354,794,491,777,618))
    shape(ink,(242,610),(280,479),(257,430),(318,409),(357,485),(542,462),(587,380),(659,401),(617,492),(666,619))
    shape("35716a 163b46",(251,607),(291,479),(269,432),(312,416),(351,495),(550,471),(593,389),(648,405),(607,492),(653,619))
    shape("d88c49",(586,395),(610,398),(574,484),(547,488))
    oval(ink,560,480,13,13)
    oval(gold,560,479,8,8)
    shape(ink,(319,424),(532,384),(546,442),(470,477),(501,523),(444,500),(425,548),(405,481))
    shape("ff6341 b82932",(324,426),(531,392),(533,437),(452,473),(482,509),(439,490),(425,526),(412,474))
    oval("ff8451 cb2931",431,472,25,20,-.3)
    shape("ffc185",(416,470),(421,456,440,451,448,465),(435,462,428,462,416,470))


def shiba():
    shape(ink,(257,238),(224,190,214,55,242,39),(264,23,365,91,392,137),(544,116),(586,51,678,1,697,23),(722,50,704,194,666,246),(696,297),(682,294),(695,330),(677,326),(662,415,545,448,425,457),(307,466,220,402,205,336),(190,340),(204,310),(187,315),(213,274))
    shape("ffbb49 e36b27",(264,236),(237,161,222,69,249,48),(278,47,355,103,381,143),(563,119),(606,60,674,23,690,32),(705,59,690,193,653,242),(682,283),(667,281),(681,316),(667,313),(644,403,532,440,421,447),(317,453,237,399,214,325),(205,327),(220,297),(202,302),(225,268))
    shape("963734 f39560",(266,203),(249,159,236,79,256,68),(281,73,336,129,345,155))
    shape("923039 ff9e62",(574,151),(603,102,664,45,678,52),(691,77,668,185,647,208))
    shape(cream,(281,195),(257,126),(280,146),(274,114),(318,164))
    shape(cream,(600,162),(650,101),(643,133),(666,117),(637,199))
    shape("ffbd4c e56b24",(211,298),(243,163,317,115,428,107),(557,93,646,161,665,303),(645,373,283,431,211,298))
    shape("fff6d7 ffda99",(212,304),(229,283,265,303,308,335),(361,374,422,335,485,314),(552,293,598,333,664,271),(660,290),(676,281),(662,303),(678,314),(639,403,554,431,424,447),(309,455,232,385,214,326),(205,327),(218,303))
    shape("ffdc85",(229,254),(239,203,270,169,312,152),(287,171,263,206,258,220),(254,210))
    for center, height, angle in [(301,237,.42),(481,236,-.52)]:
        oval("b85228",center,height+5,30,16,angle)
        oval(cream,center,height,29,15,angle)
    for center, height, angle in [(307,287,.29),(469,284,-.28)]:
        oval("ac4126",center,height,29,29)
        oval(ink,center,height+3,27,29)
        oval("a45932",center-2,height+9,20,20)
        gaze = center + (1 if center < 400 else -7)
        oval("281b26",gaze,height+9,18,21)
        oval(white,gaze-6,height,7,7)
        oval(gold,gaze+11,height+19,4,4)
        oval(ink,center,height-19,34,7,angle)
    for center, height in [(258,324),(530,324)]:
        oval("ffac77",center,height,29,12)
        for offset in (-12,0,12):
            oval("ffdf99",center+offset,height,2,6,.5)
    oval("e69a5c",380,377,91,49)
    oval("fff9df ffebbe",380,370,95,58)
    shape(ink,(370,349),(372,378),(361,391,341,395,326,380),(330,395,349,404,369,393),(393,410,418,394,428,379),(404,393,386,390,379,378),(378,349))
    shape(ink,(384,396),(396,391),(413,388),(435,412,398,430,384,396))
    shape("ff9d84 ed5260",(390,397),(402,396),(411,393),(426,410,402,421,390,397))
    shape(ink,(335,338),(334,315,412,311,411,336),(411,350,388,368,374,368),(360,368,335,351,335,338))
    oval("82514a",367,330,21,5,-.1)
    oval(white,353,332,7,3,-.2)
    for center, height in [(320,362),(334,355),(340,369),(411,360),(426,366),(420,350)]:
        oval("ca824c",center,height,3,3)
    shape(ink,(297,154),(276,105,322,54,410,37),(503,13,564,49,583,114),(592,144),(319,174))
    shape("44827a 19404a",(306,148),(290,103,344,57,414,45),(500,22,553,55,575,116),(578,136))
    shape("659885",(315,123),(327,58,417,48,449,43),(400,55,370,75,359,111))
    shape(ink,(567,125),(478,92,314,119,248,172),(211,213,362,223,452,177),(503,153,544,149,578,142))
    shape("3a716c 163943",(564,134),(459,101,315,133,255,177),(231,201,353,215,446,170),(490,150,535,140,564,134))
    shape(gold,(252,181),(318,133,450,111,542,131),(443,121,311,148,252,181))
    oval(gold,434,81,24,17,-.6)
    shape("763e31",(414,95),(443,90,422,73,453,67),(430,80,449,92,414,95))


def counter():
    box("71313a",0,591,800,800)
    box("ffbd69 b25233",0,600,800,800)
    for height in (639,715,785):
        box("963e30",0,height,800,height+3)
        box("ffd47b",0,height+3,800,height+5)
    for center, height, wide in [(85,618,79),(45,661,82),(748,698,91),(745,754,66),(153,767,81)]:
        oval("ffca71",center,height,wide,3)
    oval("883433",434,746,288,48)
    oval(ink,412,728,266,63)
    oval("ffefbd b9785b",412,724,259,60)
    oval(white,412,715,258,56)
    oval("eeb47a",411,718,234,46)
    oval("b76242",400,725,198,38)
    oval(ink,691,577,78,67,-.33)
    oval("ffb438 d35928",691,577,71,60,-.33)
    oval(ink,656,601,80,51,-.17)
    oval("fff7d5 f3b577",656,601,74,45,-.17)
    for center, height in [(622,595),(664,598)]:
        shape("a15139",(center,height+46),(center-13,height+35,center-9,height+10,center+4,height),(center-2,height+18,center-3,height+33,center+7,height+43))


def cup():
    oval(ink,593,670,74,50,-.5)
    oval("fff6d0 c78662",593,670,66,42,-.5)
    oval(ink,594,670,46,26,-.5)
    oval("af5435",594,670,39,20,-.5)
    shape(ink,(215,620),(212,692,269,729,315,743),(319,755),(354,773,468,773,502,754),(509,743),(563,721,605,679,603,620))
    shape("fff9de d58b62",(223,621),(221,684,272,722,322,737),(326,749),(371,765,463,763,497,748),(502,737),(559,712,596,675,595,620))
    shape("fff4cc",(233,646),(246,700,318,746,432,741),(361,735,313,712,300,663))
    shape("246064",(230,659),(287,731,531,736,589,651),(546,747,282,746,230,659))
    oval(ink,409,618,194,76)
    oval("fffdf0 fff0c4",409,617,187,70)
    oval("c07953 fff8de",409,617,173,60)
    oval("79311f b95427",409,623,169,54)
    oval("e07c32 ffbb52",409,625,162,50)
    oval("9d3c1e d86b28",409,624,151,45)
    shape("ffdb81",(264,624),(276,586,383,576,428,584),(369,585,303,592,291,618),(264,655,410,674,487,655),(423,680,257,662,264,624))
    shape(cream,(519,601),(578,641,485,666,412,665),(517,657,542,630,519,601))
    shape(white,(346,643),(345,633,366,631,377,621),(398,605,431,613,444,623),(456,634,481,632,476,645),(470,658,436,650,414,648),(388,646,355,660,346,643))
    for center, height, angle in [(339,619,.32),(380,601,.12),(431,600,-.13),(477,615,-.32)]:
        oval("ffcd78",center,height,23,11,angle)
        oval(white,center,height,20,10,angle)
    for center, height, size in [(295,628,4),(307,636,2),(493,642,3),(503,638,2),(519,618,3),(321,599,2)]:
        oval(cream,center,height,size,size*.55)


def pour():
    oval(ink,100,442,68,88,.45)
    oval("b5d9cb 416574",100,442,60,80,.45)
    oval(ink,101,443,39,60,.45)
    oval("ac5536",101,443,33,53,.45)
    shape(ink,(149,331),(201,328,265,375,304,418),(334,436),(331,461),(300,469),(242,572),(211,597,94,541,85,505))
    shape("ffe2a3 537582",(155,339),(299,424),(325,440),(324,455),(294,462),(237,565),(199,579,107,535,93,504))
    shape("fffbce 6f9596",(156,352),(201,397),(138,536),(110,524),(96,505))
    shape("688d95 203b4e",(202,392),(269,426),(211,562),(181,557),(147,541))
    shape("fff5bc d88947",(275,435),(294,444),(232,560),(215,562))
    shape("e3fcdf",(185,397),(193,406),(136,520))
    shape("ffe0a0",(101,502),(131,531,199,561,237,560),(228,573,124,544,101,502))
    shape(ink,(146,338),(164,305,259,364,303,413),(315,424,334,424,337,446),(333,467,305,455,283,452),(219,436,138,367,146,338))
    shape("9ec1bb 324252",(154,342),(169,318,261,377,296,415),(308,430,327,431,330,444),(319,456,285,445,276,443),(200,405,151,358,154,342))
    shape("fff4c5 fffef3",(184,381),(223,395,262,416,294,429),(315,436,331,432,335,453),(341,493,329,571,344,618),(341,625,327,622,328,617),(332,583,328,489,320,463),(317,448,303,448,281,445),(243,433,198,400,184,381))
    oval(ink,78,470,60,70,-.3)
    oval("ffb74b d45d25",78,470,53,63,-.3)
    shape(ink,(37,428),(51,395,105,385,145,411),(169,428,162,447,151,454),(166,475,151,493,137,493),(138,524,95,530,60,512),(32,500,23,459,37,428))
    shape("fff8d7 f5b671",(41,435),(52,405,102,391,140,416),(159,428,156,446,139,453),(158,473,141,488,129,487),(134,513,99,524,63,505),(43,494,32,459,41,435))
    shape("9e4932",(149,459),(136,448,119,447,98,450),(117,439,142,446,151,450))
    shape("9e4932",(134,495),(125,484,105,481,91,482),(102,474,126,477,138,487))


def chunk(name, data):
    return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))


def png():
    data = bytearray()
    for top, bottom in zip(canvas[::2], canvas[1::2]):
        data.append(0)
        for index in range(0, len(top), 6):
            for offset in range(index, index+3):
                data.append((top[offset]+top[offset+3]+bottom[offset]+bottom[offset+3]+2)//4)
    header = struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(data, 9)) + chunk(b"IEND", b"")


if __name__ == "__main__":
    cafe()
    uniform()
    shiba()
    counter()
    cup()
    pour()
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(png())
    (output / "entry.txt").write_bytes(TITLE.encode("utf-8"))
