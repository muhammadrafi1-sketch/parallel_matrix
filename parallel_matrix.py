import multiprocessing
import random
import time

# Inisialisasi variabel global untuk worker process agar tidak ada duplikasi memori berlebih
mat_A = None
mat_B = None

def init_worker(shared_A, shared_B):
    global mat_A, mat_B
    mat_A = shared_A
    mat_B = shared_B

def compute_row(row_index):
    # Mengalikan baris ke-row_index dari mat_A dengan seluruh kolom mat_B
    row_A = mat_A[row_index]
    cols_B = len(mat_B[0])
    inner_dim = len(mat_B)
    
    result_row = []
    for col_j in range(cols_B):
        val = 0
        for k in range(inner_dim):
            val += row_A[k] * mat_B[k][col_j]
        result_row.append(val)
    return result_row

def matrix_multiply_sequential(A, B):
    rows_A = len(A)
    cols_A = len(A[0])
    cols_B = len(B[0])
    
    # Inisialisasi matriks hasil C
    C = [[0] * cols_B for _ in range(rows_A)]
    for i in range(rows_A):
        for j in range(cols_B):
            val = 0
            for k in range(cols_A):
                val += A[i][k] * B[k][j]
            C[i][j] = val
    return C

def generate_matrix(rows, cols, seed=42):
    random.seed(seed)
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]

def main():
    # Menggunakan NRP 152024126
    nrp = 152024126
    print("==================================================")
    print("     KOMPUTASI PARALEL - PERKALIAN MATRIKS        ")
    print(f"     NRP: {nrp} (NRP Genap)                      ")
    print("==================================================")
    
    # Ukuran matriks (300x300 cukup besar untuk menunjukkan perbedaan performa)
    N = 300
    print(f"Menggenerasi matriks acak berukuran {N}x{N}...")
    A = generate_matrix(N, N, seed=nrp)
    B = generate_matrix(N, N, seed=nrp + 1)
    
    # ------------------ SEQUENTIAL ------------------
    print("\n[SEKUENSIAL] Memulai perkalian matriks...")
    start_seq = time.time()
    result_seq = matrix_multiply_sequential(A, B)
    end_seq = time.time()
    time_seq = end_seq - start_seq
    print(f"[SEKUENSIAL] Selesai dalam: {time_seq:.4f} detik")
    
    # ------------------ PARALEL ------------------
    num_cores = multiprocessing.cpu_count()
    print(f"\n[PARALEL] Memulai perkalian matriks dengan {num_cores} Core...")
    start_par = time.time()
    
    # Kita menggunakan Pool dengan initializer untuk membagi data matriks
    with multiprocessing.Pool(processes=num_cores, initializer=init_worker, initargs=(A, B)) as pool:
        result_par = pool.map(compute_row, range(N))
        
    end_par = time.time()
    time_par = end_par - start_par
    print(f"[PARALEL] Selesai dalam: {time_par:.4f} detik")
    
    # Verifikasi kecocokan hasil
    is_correct = (result_seq == result_par)
    print(f"\nVerifikasi Hasil: {'COCOK (SAMA PERSIS)' if is_correct else 'TIDAK COCOK'}")
    
    # Analisis Kinerja
    speedup = time_seq / time_par if time_par > 0 else 0
    efficiency = speedup / num_cores
    
    print("\n---------------- Analisis Kinerja ----------------")
    print(f"Waktu Sekuensial : {time_seq:.4f} detik")
    print(f"Waktu Paralel    : {time_par:.4f} detik")
    print(f"Speedup          : {speedup:.2f}x")
    print(f"Efisiensi        : {efficiency * 100:.2f}%")
    print("==================================================")

if __name__ == "__main__":
    main()
