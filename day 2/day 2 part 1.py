color = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}
new = 0
old = 0
distance = 0

pattern = 'gogvbvbrgbbrrovogvgovgoboobbooogrvogoovbgvvrbbgbgoovrbbvgobgrgbgrvorbovvbbbbbvobgrovoggbvogbgvggggorovbggbogovrrrogvbroovgvoobbgbgoobbggvbgoooggooboobgoorrrovobgbrvogvoggrbogrbovboooborvggvovrbobvooobvbgorobrbgvgobbogbbvvbooobooggobggobovoogvogobobbggbbbbobbbvboovrobrrvgovgrggobvvobrbvvvorbobvoboovrgrobvvoobvbrrbobvooobobovobrovobvvrbbbgvbbrvrovbobgrgvovoobrovrboogggvbboobbvgbbobrvvvorgooogbbggbbrggovgbrrvvrboggbbrbrrvovrbggogvvvvooogobovvggvrboggrgbrbogrvggbbbbbrroogobbgbovrbovovbboggboborbvrvrbgoobbbbobrbvvvgvrbvrvrgbvoobvvvvvbgvbbvbobvgbgvoroborrborrbrbgvobgobrborogbovrorgvgobogvrbvgvbbvgbvorogvobbggbrogooboobrgrbovvbbovgbbrrbgogoorrgbvovvogovogvbggggbbbvogobbgoorbvgvbvrvbbrgggbbrgvoovvgobbbvbogbvbovrgooboogvvbrbovoggrbooogrorgogbrgorrrorvovoovovoogrbgbgvbbbvrvgvobbbvrbgobboovrgvbooooovgboorogbbbbrrvgvgovbogroggbooorvvooovbboobrbbvoobrgbobovvvobooboogbrvvbbbrogrbobrggvborbbogboovoovbovrrobgovgbbbbrbvgrroobovbbrrboorvogobvoovrbbobbgbovbogbgovbrobrgooogrgrbrvvvgobbggorggvrobvgbbvvooogoovrbbvoogvooorv'

for i, j in enumerate(pattern):
    if color[j] <= old:
        new = 6 - old
    elif i != 0:
        new = -old
    
    if j == 'r':
        distance += new
    if j == 'o':
        distance += new + 1
    if j == 'y':
        distance += new + 2
    if j == 'g':
        distance += new + 3
    if j == 'b':
        distance += new + 4
    if j == 'v':
        distance += new + 5

    old = color[j]

print(distance)


