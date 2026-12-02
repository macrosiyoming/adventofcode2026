color = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

count = {
    'r' : 0,
    'o' : 0,
    'y' : 0,
    'g' : 0,
    'b' : 0,
    'v' : 0
}

new = 0
old = 0
distance = 0

pattern = 'gogvbvbrgbbrrovogvgovgoboobbooogrvogoovbgvvrbbgbgoovrbbvgobgrgbgrvorbovvbbbbbvobgrovoggbvogbgvggggorovbggbogovrrrogvbroovgvoobbgbgoobbggvbgoooggooboobgoorrrovobgbrvogvoggrbogrbovboooborvggvovrbobvooobvbgorobrbgvgobbogbbvvbooobooggobggobovoogvogobobbggbbbbobbbvboovrobrrvgovgrggobvvobrbvvvorbobvoboovrgrobvvoobvbrrbobvooobobovobrovobvvrbbbgvbbrvrovbobgrgvovoobrovrboogggvbboobbvgbbobrvvvorgooogbbggbbrggovgbrrvvrboggbbrbrrvovrbggogvvvvooogobovvggvrboggrgbrbogrvggbbbbbrroogobbgbovrbovovbboggboborbvrvrbgoobbbbobrbvvvgvrbvrvrgbvoobvvvvvbgvbbvbobvgbgvoroborrborrbrbgvobgobrborogbovrorgvgobogvrbvgvbbvgbvorogvobbggbrogooboobrgrbovvbbovgbbrrbgogoorrgbvovvogovogvbggggbbbvogobbgoorbvgvbvrvbbrgggbbrgvoovvgobbbvbogbvbovrgooboogvvbrbovoggrbooogrorgogbrgorrrorvovoovovoogrbgbgvbbbvrvgvobbbvrbgobboovrgvbooooovgboorogbbbbrrvgvgovbogroggbooorvvooovbboobrbbvoobrgbobovvvobooboogbrvvbbbrogrbobrggvborbbogboovoovbovrrobgovgbbbbrbvgrroobovbbrrboorvogobvoovrbbobbgbovbogbgovbrobrgooogrgrbrvvvgobbggorggvrobvgbbvvooogoovrbbvoogvooorv'

for i in pattern:
    if i == 'r':
        count['r'] += 1
    if i == 'o':
        count['o'] += 1
    if i == 'y':
        count['y'] += 1
    if i == 'g':
        count['g'] += 1
    if i == 'b':
        count['b'] += 1
    if i == 'v':
        count['v'] += 1

new_pattern = f'{'r' * count['r']}{'v' * count['v']}{'b' * count['b']}{'g' * count['g']}{'y' * count['y']}{'o' * count['o']}'

for i, j in enumerate(new_pattern):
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