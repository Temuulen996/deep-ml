import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    A_arr = np.asarray(A, dtype=float)
    T_arr = np.asarray(T, dtype=float)
    S_arr = np.asarray(S, dtype=float)
    # 1. Бүгд 2 хэмжээст (матриц) эсэх, T болон S квадрат эсэхийг шалгах
    if A_arr.ndim != 2 or T_arr.ndim != 2 or S_arr.ndim != 2:
        return -1
    if A_arr.shape[0] != A_arr.shape[1] or S_arr.shape[0] != S_arr.shape[1]:
        return -1
    # 2. Урвуулагчтай эсэхийг тодорхойлогчоор шалгах
    det_T = np.linalg.det(T_arr)
    det_S = np.linalg.det(S_arr)

    tol = 1e-12
    if np.isclose(det_T, 0.0 , atol=tol) or np.isclose(det_S, 0.0 , atol=tol):
        return -1
    # Компьютер дээр хөвөгч таслалтай (float) тооны тооцоололд жижигхэн дутуу/илүү гарсан алдаа (rounding error) байнга гардаг. Жишээ нь математикийн хувьд тодорхойлогч нь 0 байх ёстой сингуляр матрицын хувьд np.linalg.det() заримдаа 0.0 биш, харин 1e-17 эсвэл -2.4e-16 гэх мэт маш жижиг тоо гаргаж болно. гэж бичвэл 1e-17 нь 0.0-тэй тэнцүү биш тул «урвуулагчтай» гэж андуураад цааш явчихна.

    # 3. Үржвэрийн хэмжээ таарч байгаа эсэх (T^(-1) нь T.shape тул A-ийн мөр T-тэй ижил байх ёстой)
    if T_arr.shape[1] != A_arr.shape[0] or A_arr.shape[1] != S_arr.shape[0]:
        return -1

    # 4. T^(-1) * A * S бодолт (solve ашиглан тоон тогтвортой байдлыг хадгална)
    T_inv_A = np.linalg.solve(T_arr, A_arr)
    result = T_inv_A @ S_arr


    return result.tolist()