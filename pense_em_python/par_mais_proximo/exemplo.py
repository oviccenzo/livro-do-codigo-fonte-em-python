import math
import random
import time
import csv


# Calcula a distância euclidiana entre dois pontos p1 e p2 (tuplas (x, y))
def dist(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


# Solução por Força Bruta: verifica todas as combinações possíveis O(n²)
def closest_pair_brute_force(points):
    min_dist = float('inf')
    n = len(points)
    for i in range(n - 1):
        p1 = points[i]
        for j in range(i + 1, n):
            d = math.hypot(p1[0] - points[j][0], p1[1] - points[j][1])
            if d < min_dist:
                min_dist = d
    return min_dist


# Encontra a menor distância dentro da faixa (strip) ordenada por Y em tempo O(n)
def strip_closest(strip, d):
    min_dist = d
    size = len(strip)
    for i in range(size):
        j = i + 1
        # Verifica apenas pontos cuja diferença vertical é menor que min_dist
        while j < size and (strip[j][1] - strip[i][1]) < min_dist:
            dist_c = dist(strip[i], strip[j])
            if dist_c < min_dist:
                min_dist = dist_c
            j += 1
    return min_dist


# Função recursiva principal: Divisão e Conquista O(n log n)
def closest_util(points_x, points_y):
    n = len(points_x)

    # Caso base: poucos pontos -> força bruta
    if n <= 3:
        return closest_pair_brute_force(points_x)

    mid = n // 2
    mid_point = points_x[mid]

    # Divide points_y nas metades esquerda e direita mantendo a ordenação por Y
    points_yl = []
    points_yr = []
    for p in points_y:
        is_left = (p[0] < mid_point[0]) or (p[0] == mid_point[0] and p[1] < mid_point[1])
        if is_left and len(points_yl) < mid:
            points_yl.append(p)
        else:
            points_yr.append(p)

    # Calcula recursivamente a menor distância em cada metade
    dl = closest_util(points_x[:mid], points_yl)
    dr = closest_util(points_x[mid:], points_yr)

    d = min(dl, dr)

    # Constrói a faixa (strip) contendo pontos próximos à linha divisória mid_point[0]
    strip = [p for p in points_y if abs(p[0] - mid_point[0]) < d]

    # Retorna a menor distância entre as metades e a faixa central
    return min(d, strip_closest(strip, d))


# Função wrapper que ordena por X e Y inicialmente e chama a recursão
def closest(points):
    points_x = sorted(points, key=lambda p: (p[0], p[1]))
    points_y = sorted(points, key=lambda p: (p[1], p[0]))
    return closest_util(points_x, points_y)


# Roda os experimentos comparativos e salva em results.csv
def run_experiments(sizes):
    with open("results.csv", mode="w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["n", "time_brute", "time_dc"])

        for n in sizes:
            print(f"\n========== Testando n = {n} ==========")
            points = [(random.uniform(0.0, 10000.0), random.uniform(0.0, 10000.0)) for _ in range(n)]

            for i in range(min(5, n)):
                print(f"Ponto {i + 1}: ({points[i][0]:.2f}, {points[i][1]:.2f})")

            # Mede o tempo da Força Bruta
            start_t = time.perf_counter()
            min_dist_brute = closest_pair_brute_force(points)
            time_brute = time.perf_counter() - start_t

            print(f"\nMenor distancia (Força Bruta): {min_dist_brute:.6f}")
            print(f"Tempo Força Bruta: {time_brute:.6f} segundos")

            # Mede o tempo da Divisão e Conquista
            start_t = time.perf_counter()
            min_dist_dc = closest(points)
            time_dc = time.perf_counter() - start_t

            print(f"Menor distancia (Divide and Conquer): {min_dist_dc:.6f}")
            print(f"Tempo Divide and Conquer: {time_dc:.6f} segundos")

            writer.writerow([n, f"{time_brute:.6f}", f"{time_dc:.6f}"])

    print("\n========================================")
    print("Resultados dos testes salvos em 'results.csv'")
    print("========================================")


if __name__ == "__main__":
    # Tamanhos ajustados para execução rápida em Python (interpretado)
    # Como Python é mais lento que C em laços puros O(n²), N=20.000 já evidencia bem a curva
    test_sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]
    run_experiments(test_sizes)