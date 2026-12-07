# adventofcode.com
# Day 2
# https://adventofcode.com/2026/day/2

def distance(start, end):
	order = ['r','o','y','g','b','v']
	start_index = order.index(start)
	end_index = order.index(end)
	if end_index > start_index:
		return end_index - start_index
	else:
		return len(order) - (start_index - end_index)

def run_program(program):
	program_list = list(program)
	location = "r" # always start on red
	distance_traveled = 0
	for color in program_list:
		distance_traveled += distance(location, color)
		location = color

	return distance_traveled

def maximize_program(program):
	'''
	Maximizes the distance traveled for a given program by rearranging the colors.
	'''
	program_list = list(program)
	maximized_program_list = sorted(program_list, key=lambda x: ['r','v','b','g','y','o'].index(x))
	maximized_program = "".join(maximized_program_list)
	# print(f'{program} → {maximized_program}')
	return run_program(maximized_program)

puzzle_program = "vgrgbgrrbgrobgbrvrgrbrooggrggggoggrorrgvvgrrovgvgbgbrgvbrgoroggrrrrorrrogbrogogrggbrrrovggbrrvrogvrgbboogrbbvvoorvggrbbooorbbovroobrorrgogbgggggorbogbbrbrooogbrvgvoogovvobborgvgvgovrgbvobgogrvroorbgrbgrroogorvggrogvrrvoogooggobobrrgborgvrogbgbvvrvgvoobrborrbgrbrbgvvgogoovbooororovgrrgrgbbgggroovoorrrrorvbrbrrobrggrrrbgogogggvvgrvbbrooggbbbobrroggggorovbbrgrovggogogogrbgvgbgobvrbbobgogvorvbbogorobvvovrorvororgbogorggvgborrrrrvoggoogogrvogorrggrrgbvbobgovrrbrrrbrgorbrvogovvgrgvbrbvbbbbrvoobogrbrogbgroborbrrobrgoorbrovorvobgbggbbgoborggorgorovrbobgbggogoogrborrorvrggbggobbbrbgrrggbggrrggvrbvrroovvgrrbbrrororgbbgobvogoorogvgogvgrorrogrgbrgroggovborgbrobbgogvvvbrgrrgbbrvrorrvvbrvorgbbbooroobbbooorvrgvgbggogggorgrrgrbgbbooobgbrrgrbrbbobvbobrgvroooovorvgggbgobbbbbbgorrrvvrrggvbggobroggoggrrogvoogorrgrgrbggbbggbrrobbrrbrggogorvgggvrgoggbrooggovorggoorvrgooovbggorvggrbrorbbrvoovogobgobgvbgbggrrgorrrorvogbrobogggrrgorgbrooorgrvrgrggobggrgrrbggobrrvrgbrbobbvorrbboobbrgvoogrrrrgoorgbobvbvgbrvggvoorvggvorgggvrrbgbroborgrgggoooobborggorvbgvrrvbgobogbogogrrgoggvbogrbvgvg"

# print(run_program("roygbv"))
# print(run_program("vbgyor"))
# print(run_program("vvvvvv"))
print(run_program(puzzle_program))

# print("maximize passes")
# print(run_program("vrvbvg"))
# print(run_program("rvvvbg"))
# print(maximize_program("vrvbvg"))
# print(maximize_program("groovyyoyo"))
# print(maximize_program("roygbvroygbvroygbv"))
print(maximize_program(puzzle_program))
