import numpy as np
import random
import math

# KHỐI 1: TẠO QUẦN THỂ BAN ĐẦU
def create_initial_population(pop_size, num_cities):
    population = []
    for _ in range(pop_size):
        individual = list(range(num_cities))
        random.shuffle(individual)
        population.append(individual)
    return population

# HÀM TÍNH KHOẢNG CÁCH TỔNG (HÀM MỤC TIÊU)
def total_distance(individual, dist_matrix):
    distance = 0
    for i in range(len(individual)):
        distance += dist_matrix[individual[i - 1]][individual[i]]
    return distance

# KHỐI 2: LAI TẠO & CHỌN LỌC
def crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end] = parent1[start:end]
    fill = [x for x in parent2 if x not in child]
    pos = 0
    for i in range(size):
        if child[i] is None:
            child[i] = fill[pos]
            pos += 1
    return child

def selection(population, dist_matrix):
    sorted_pop = sorted(population, key=lambda ind: total_distance(ind, dist_matrix))
    return sorted_pop[:len(population)//2]  # giữ lại 50% cá thể tốt nhất

# KHỐI 3: SINH SẢN
def reproduce(parents, dist_matrix):
    offspring = []
    while len(offspring) < len(parents):
        p1, p2 = random.sample(parents, 2)
        child = crossover(p1, p2)
        offspring.append(child)
    return offspring

# KHỐI 4: XÂY DỰNG QUẦN THỂ MỚI
def build_new_population(parents, offspring):
    return parents + offspring

# KHỐI 5: ĐỘT BIẾN
def mutate(individual, mutation_rate=0.1):
    for _ in range(int(len(individual) * mutation_rate)):
        i, j = random.sample(range(len(individual)), 2)
        individual[i], individual[j] = individual[j], individual[i]
    return individual

# KHỐI 6: ÁP DỤNG LOCAL SEARCH (2-opt)
def two_opt(individual, dist_matrix):
    best = individual
    improved = True
    while improved:
        improved = False
        for i in range(1, len(individual) - 2):
            for j in range(i + 1, len(individual)):
                if j - i == 1:
                    continue
                new_route = best[:]
                new_route[i:j] = best[j - 1:i - 1:-1]
                if total_distance(new_route, dist_matrix) < total_distance(best, dist_matrix):
                    best = new_route
                    improved = True
        individual = best
    return best

# KHỐI 7: ĐÁNH GIÁ & ĐIỀU KIỆN DỪNG
def HGA(dist_matrix, pop_size=50, generations=200, mutation_rate=0.1, local_search=True):
    num_cities = len(dist_matrix)
    population = create_initial_population(pop_size, num_cities)

    best_global = None
    best_distance = float('inf')

    for gen in range(generations):
        # Chọn lọc
        parents = selection(population, dist_matrix)
        # Sinh sản
        offspring = reproduce(parents, dist_matrix)
        # Đột biến
        offspring = [mutate(ind, mutation_rate) for ind in offspring]
        # Áp dụng local search
        if local_search:
            offspring = [two_opt(ind, dist_matrix) for ind in offspring]
        # Xây dựng quần thể mới
        population = build_new_population(parents, offspring)

        # Đánh giá
        best = min(population, key=lambda ind: total_distance(ind, dist_matrix))
        best_dist = total_distance(best, dist_matrix)

        # In ra nếu chia hết cho 50 hoặc giá trị thay đổi
        if gen % 50 == 0 or gen==generations-1 or best_dist < best_distance:
            print(f"Thế hệ {gen+1}: quãng đường tốt nhất = {best_dist}")
            print(f"   Lộ trình tối ưu: {best}")

        if best_dist < best_distance:
            best_distance = best_dist
            best_global = best

    return best_global, best_distance

# KHỐI 8: ĐƯA RA KẾT QUẢ
def solve_HGA(data, is_distance_matrix=True):
    if not is_distance_matrix:
        # Trường hợp đầu vào là tọa độ → tạo ma trận khoảng cách
        coords = np.array(data)
        n = len(coords)
        dist_matrix = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                dist_matrix[i][j] = np.linalg.norm(coords[i] - coords[j])
    else:
        dist_matrix = np.array(data)

    best_route, best_dist = HGA(dist_matrix)
    print("\nKẾT QUẢ CUỐI CÙNG")
    print("Lộ trình tối ưu:", best_route)
    print("Tổng quãng đường:", best_dist)
    return best_route, best_dist

# KHỐI NHẬP DỮ LIỆU TỪ BÀN PHÍM
def input_data():
    print("Chọn loại đầu vào:")
    print("1 - Ma trận khoảng cách")
    print("2 - Tọa độ (x, y)")
    choice = input("Nhập lựa chọn của bạn (1 hoặc 2): ")

    if choice == "1":
        n = int(input("Nhập số điểm (số hàng/cột của ma trận): "))
        print("Nhập ma trận khoảng cách, mỗi hàng cách nhau bằng dấu cách:")
        matrix = []
        for i in range(n):
            row = list(map(float, input(f"Hàng {i+1}: ").split()))
            matrix.append(row)
        return matrix, True

    elif choice == "2":
        n = int(input("Nhập số điểm (số tọa độ): "))
        print("Nhập các tọa độ (x y) mỗi dòng:")
        coords = []
        for i in range(n):
            x, y = map(float, input(f"Điểm {i+1}: ").split())
            coords.append([x, y])
        return coords, False
    else:
        print("Lựa chọn không hợp lệ!")
        exit()

# CHẠY CHƯƠNG TRÌNH CHÍNH
if __name__ == "__main__":
    data, is_dist = input_data()
    solve_HGA(data, is_distance_matrix=is_dist)
