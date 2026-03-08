# ==========================================================
# BIG-O SORULARI - S1'den S33'e
# Python + Açıklama Satırları + Örnek Çalıştırmalar
# ==========================================================


# ==========================================================
# A) O(1) – Sabit Zaman / Sabit Alan
# ==========================================================

# S1. Bir dizinin ilk elemanını döndür
# Time: O(1), Space: O(1)
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
def first_element(arr):
    # Dizinin ilk elemanını döndürür.
    return arr[0]

print("S1:", first_element(arr))
# Bu fonksiyon dizinin ilk elemanına doğrudan erişir.
# Dizi boyutu artsa da yapılan işlem sayısı değişmez.
# Bu nedenle zaman karmaşıklığı O(1)’dir.
# Ekstra bir veri yapısı kullanılmadığı için alan karmaşıklığı da O(1)’dir.


# S2. Bir sayının tek mi çift mi olduğunu kontrol et
# Time: O(1), Space: O(1)
def is_even(x):
    # Sayının 2 ile bölümünden kalan 0 ise sayı çifttir.
    return x % 2 == 0

print("S2:", 8, "çift mi?", is_even(8))
print("S2:", 7, "çift mi?", is_even(7))
# Bu fonksiyon sayının 2 ile bölümünden kalanı kontrol eder.
# Kalan 0 ise sayı çifttir.
# Sabit sayıda işlem yaptığı için zaman karmaşıklığı O(1)’dir.
# Ekstra veri yapısı kullanılmadığı için alan karmaşıklığı O(1)’dir.


# S3. İki sayıyı yer değiştir (swap)
# Time: O(1), Space: O(1)
def swap(a, b):
    # Eski a değerini kaybetmemek için geçici değişkende tutuyoruz.
    temp = a

    # b'nin değerini a'ya veriyoruz.
    a = b

    # Eski a değerini b'ye veriyoruz.
    b = temp

    return a, b

a, b = 5, 9
a, b = swap(a, b)
print("S3: swap sonrası ->", a, b)
# Bu algoritma iki değişkenin değerini geçici bir değişken kullanarak yer değiştirir.
# Sabit sayıda atama işlemi yaptığı için zaman karmaşıklığı O(1)’dir.
# Sadece bir ek değişken kullandığı için alan karmaşıklığı da O(1)’dir.


# S4. Verilen bir sayıya 10 ekle ve yazdır
# Time: O(1), Space: O(1)
def add_ten_and_print(x):
    # x sayısına 10 ekler ve sonucu yazdırır.
    print("S4:", x + 10)

add_ten_and_print(15)
# Bu fonksiyon verilen sayıya 10 ekleyip sonucu yazdırır.
# Sabit sayıda işlem yaptığı için zaman karmaşıklığı O(1)’dir.
# Ekstra veri yapısı kullanılmadığı için alan karmaşıklığı O(1)’dir.



# ==========================================================
# B) O(n) – Tek Tur (Lineer)
# ==========================================================

# S5. n elemanlı dizideki elemanların toplamını bul
# Time: O(n), Space: O(1)
def sum_array(arr):
    total = 0  # Toplamı tutar.

    for x in arr:  # Dizideki her elemanı gezer.
        total += x  # Elemanı toplama ekler.

    return total

arr = [2, 4, 6, 8]
print("S5:", sum_array(arr))
# Bu algoritmada dizinin tüm elemanları bir kez gezilerek toplam hesaplanır.
# Her eleman için sabit işlem yapıldığı için zaman karmaşıklığı O(n)’dir.
# Sadece toplamı tutan sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# S6. Dizide kaç tane negatif sayı var say
# Time: O(n), Space: O(1)
def count_negatives(arr):
    count = 0  # Negatif sayı adedi

    for x in arr:  # Her elemanı gezer
        if x < 0:  # Negatif mi kontrol eder
            count += 1

    return count

arr = [3, -1, 5, -7, 0, -2]
print("S6:", count_negatives(arr))
# Bu algoritmada dizideki tüm elemanlar bir kez kontrol edilir.
# Her eleman için negatif olup olmadığına bakıldığı için zaman karmaşıklığı O(n)’dir.
# Yalnızca bir sayaç kullanıldığı ve ek veri yapısı oluşturulmadığı için alan karmaşıklığı O(1)’dir.


# S7. Dizide x var mı? (lineer arama)
# Time: O(n), Space: O(1)
def linear_search(arr, x):
    for item in arr:  # Diziyi sırayla gezer
        if item == x:  # Aranan değer bulundu mu?
            return True
    return False  # Bulunamadıysa

arr = [10, 20, 30, 40]
print("S7:", linear_search(arr, 30))
print("S7:", linear_search(arr, 99))
# Bu algoritmada aranan eleman dizi içinde soldan sağa tek tek kontrol edilir.
# Eleman bulunana kadar arama devam eder; en kötü durumda tüm elemanlar gezilir.
# Bu nedenle zaman karmaşıklığı O(n)’dir.
# Ekstra veri yapısı kullanılmadığı için alan karmaşıklığı O(1)’dir.
# Not: Eleman ilk sıradaysa best-case zaman O(1) olur.


# S8. Dizideki en büyük elemanı bul
# Time: O(n), Space: O(1)
def find_max(arr):
    maximum = arr[0]  # İlk elemanı başlangıçta en büyük kabul et

    for x in arr:  # Tüm elemanları gez
        if x > maximum:  # Daha büyükse güncelle
            maximum = x

    return maximum

arr = [7, 3, 15, 2, 10]
print("S8:", find_max(arr))
# Bu algoritmada dizideki en büyük elemanı bulmak için tüm elemanlar bir kez kontrol edilir.
# Her eleman mevcut maksimum değerle karşılaştırıldığı için zaman karmaşıklığı O(n)’dir.
# Yalnızca tek bir maksimum değişkeni kullanıldığı için alan karmaşıklığı O(1)’dir.


# S9. Dizideki her elemanı 2 ile çarpıp aynı dizide güncelle
# Time: O(n), Space: O(1)
def double_in_place(arr):
    for i in range(len(arr)):  # Dizinin tüm indekslerini gezer
        arr[i] = arr[i] * 2     # Elemanı 2 ile çarpıp aynı yere yazar
    return arr

arr = [1, 2, 3, 4]
print("S9:", double_in_place(arr))
# Bu algoritmada dizinin tüm elemanları bir kez gezilir ve her eleman aynı dizi içinde güncellenir.
# Her eleman için sabit işlem yapıldığı için zaman karmaşıklığı O(n)’dir.
# Yeni bir dizi oluşturulmadığı için alan karmaşıklığı O(1)’dir.


# S10. Diziyi tersten yazdır (yeni dizi oluşturmadan sadece yazdırma)
# Time: O(n), Space: O(1)
def reverse_print(arr):
    print("S10:", end=" ")

    for i in range(len(arr) - 1, -1, -1):  # Sondan başa indeks gezer
        print(arr[i], end=" ")  # Elemanı yazdırır

    print()  # Alt satıra geçer

arr = [10, 20, 30, 40]
reverse_print(arr)
# Bu algoritmada dizi sondan başa doğru bir kez gezilir ve elemanlar yazdırılır.
# Tüm elemanlar bir kez işlendiği için zaman karmaşıklığı O(n)’dir.
# Yeni bir dizi veya ek veri yapısı oluşturulmadığı için alan karmaşıklığı O(1)’dir.


# ==========================================================
# C) O(n) ama Space O(n) (Yeni Yapı Oluşturma)
# ==========================================================

# S11. Dizinin aynısından bir kopya dizi oluştur
# Time: O(n), Space: O(n)
def copy_array(arr):
    new_arr = []  # Yeni kopya dizi

    for x in arr:  # Eski diziyi gezer
        new_arr.append(x)  # Elemanı yeni diziye ekler

    return new_arr

arr = [1, 2, 3, 4]
print("S11:", copy_array(arr))
# Bu algoritmada dizinin tüm elemanları bir kez gezilir ve yeni bir diziye kopyalanır.
# Her eleman için sabit işlem yapıldığı için zaman karmaşıklığı O(n)’dir.
# Yeni bir dizi oluşturulup elemanlar burada saklandığı için alan karmaşıklığı O(n)’dir.


# S12. Dizinin sadece pozitiflerini yeni bir diziye koy
# Time: O(n), Space: O(n)
def positive_filter(arr):
    positives = []  # Pozitif sayılar için yeni liste

    for x in arr:  # Tüm elemanları gezer
        if x > 0:  # Pozitif mi kontrol eder
            positives.append(x)  # Pozitifse yeni listeye ekler

    return positives

arr = [-3, 5, 0, 7, -1, 9]
print("S12:", positive_filter(arr))
# Bu algoritmada dizideki tüm elemanlar bir kez kontrol edilir.
# Pozitif olan elemanlar yeni bir listeye eklendiği için zaman karmaşıklığı O(n)’dir.
# En kötü durumda tüm elemanlar pozitif olabileceğinden alan karmaşıklığı O(n)’dir.


# S13. Dizideki elemanları tersten olacak şekilde yeni bir diziye yaz
# Time: O(n), Space: O(n)
def reverse_new_array(arr):
    new_arr = []  # Ters hali için yeni dizi

    for i in range(len(arr) - 1, -1, -1):  # Sondan başa indeks gezer
        new_arr.append(arr[i])  # Elemanı yeni diziye ekler

    return new_arr

arr = [10, 20, 30, 40]
print("S13:", reverse_new_array(arr))
# Bu algoritmada dizi sondan başa bir kez gezilir ve elemanlar yeni bir diziye eklenir.
# Tüm elemanlar bir kez işlendiği için zaman karmaşıklığı O(n)’dir.
# Ters sıradaki elemanları saklamak için yeni bir dizi oluşturulduğundan alan karmaşıklığı O(n)’dir.


# S14. Her elemanın karesini yeni bir diziye koy
# Time: O(n), Space: O(n)
def square_new_array(arr):
    squares = []  # Kareler için yeni dizi

    for x in arr:  # Tüm elemanları gezer
        squares.append(x * x)  # Elemanın karesini yeni diziye ekler

    return squares

arr = [1, 2, 3, 4]
print("S14:", square_new_array(arr))
# Bu algoritmada dizinin tüm elemanları bir kez gezilir ve her elemanın karesi alınır.
# Her eleman için sabit işlem yapıldığı için zaman karmaşıklığı O(n)’dir.
# Kareler yeni bir dizide saklandığı için alan karmaşıklığı O(n)’dir.


# ==========================================================
# D) O(n²) – İç İçe Döngü
# ==========================================================

# S15. Dizide tüm çiftleri karşılaştır: her i için her j
# Time: O(n^2), Space: O(n^2)
def compare_all_pairs(arr):
    pairs = []  # Tüm eleman çiftlerini tutacak liste

    for i in range(len(arr)):  # Dış döngü: her elemanı seçer
        for j in range(len(arr)):  # İç döngü: seçilen elemanı tüm elemanlarla eşleştirir
            pairs.append((arr[i], arr[j]))  # Oluşan çifti listeye ekler

    return pairs

arr = [1, 2, 3]
print("S15:", compare_all_pairs(arr))
# Bu algoritmada her eleman, dizideki tüm elemanlarla eşleştirilir ve tüm çiftler bir listede saklanır.
# İki iç içe döngü olduğu için toplam işlem sayısı n^2 olur.
# Bu nedenle zaman karmaşıklığı O(n^2)’dir.
# Oluşturulan tüm çiftler pairs listesinde tutulduğu için alan karmaşıklığı da O(n^2)’dir.


# S15. Dizide tüm çiftleri karşılaştır: her i için her j
# Time: O(n^2), Space: O(n^2)
def compare_all_pairs(arr):
    pairs = []  # Tüm eleman çiftlerini tutacak liste

    for i in range(len(arr)):  # Dış döngü: her elemanı seçer
        for j in range(len(arr)):  # İç döngü: seçilen elemanı tüm elemanlarla eşleştirir
            pairs.append((arr[i], arr[j]))  # Oluşan çifti listeye ekler

    return pairs

arr = [1, 2, 3]
print("S15:", compare_all_pairs(arr))
# Bu algoritmada her eleman, dizideki tüm elemanlarla eşleştirilir ve tüm çiftler bir listede saklanır.
# İki iç içe döngü olduğu için toplam işlem sayısı n^2 olur.
# Bu nedenle zaman karmaşıklığı O(n^2)’dir.
# Oluşturulan tüm çiftler pairs listesinde tutulduğu için alan karmaşıklığı da O(n^2)’dir.


# S17. İki dizinin her elemanını birbirine karşılaştır (n ve m)
# Time: O(n*m), Space: O(n*m)
def compare_two_arrays(arr1, arr2):
    comparison_count = 0
    equal_pairs = []  # Eşit olan çiftleri tutar

    for x in arr1:  # Birinci dizinin elemanlarını gezer
        for y in arr2:  # İkinci dizinin elemanlarını gezer
            comparison_count += 1
            if x == y:
                equal_pairs.append((x, y))  # Eşit çiftleri listeye ekler

    return comparison_count, equal_pairs

arr1 = [1, 2, 3]
arr2 = [2, 3, 4]
print("S17:", compare_two_arrays(arr1, arr2))
# Birinci dizinin her elemanı, ikinci dizinin tüm elemanlarıyla karşılaştırıldığı için
# dış döngü n, iç döngü m kez çalışır.
# Bu nedenle zaman karmaşıklığı O(n*m)’dir.
# Eşit olan çiftler equal_pairs listesinde saklandığı için en kötü durumda alan karmaşıklığı O(n*m)’dir.


# S18. Her eleman için kendinden sonraki elemanlarla karşılaştır (i < j)
# Time: O(n^2), Space: O(n^2)
def compare_after_self(arr):
    pairs = []  # Oluşan çiftleri tutacak liste

    for i in range(len(arr)):  # i: seçilen elemanın indeksi
        for j in range(i + 1, len(arr)):  # Kendinden sonraki elemanlarla eşleştir
            pairs.append((arr[i], arr[j]))  # Çifti listeye ekle

    return pairs

arr = [10, 20, 30, 40]
print("S18:", compare_after_self(arr))
# Bu algoritmada her eleman yalnızca kendinden sonraki elemanlarla eşleştirilir.
# İç içe döngü kullanıldığı ve toplam işlem sayısı yaklaşık n(n-1)/2 olduğu için
# zaman karmaşıklığı O(n^2)’dir.
# Oluşan çiftler pairs listesinde tutulduğu için alan karmaşıklığı da O(n^2)’dir.


# S19. n elemanlı dizinin tüm ikililerinin toplamını hesapla
# Burada her (i, j) için arr[i] + arr[j] topluyoruz, i < j
# Time: O(n^2), Space: O(1)
def sum_all_pair_sums(arr):
    total = 0  # Tüm ikili toplamların genel toplamı

    for i in range(len(arr)):  # İlk elemanı seç
        for j in range(i + 1, len(arr)):  # Kendinden sonraki elemanlarla eşleştir
            total += arr[i] + arr[j]

    return total

arr = [1, 2, 3]
print("S19:", sum_all_pair_sums(arr))
# Bu algoritmada her eleman yalnızca kendinden sonraki elemanlarla eşleştirilerek ikili toplamlar hesaplanır.
# İç içe döngü kullanıldığı için zaman karmaşıklığı O(n^2)’dir.
# Yalnızca sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# S20. Bubble Sort'un temel mantığıyla diziyi sırala (Bubble Sort => küçükten büyüğe)
# Time: O(n^2), Space: O(1)
def bubble_sort(arr):
    n = len(arr)  # Dizide kaç eleman var

    for i in range(n):  # Kaçıncı turda olduğumuzu gösterir
        for j in range(0, n - 1 - i):  # Komşu elemanları karşılaştır
            if arr[j] > arr[j + 1]:  # Soldaki büyükse yer değiştir
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

arr = [5, 1, 4, 2, 8]
print("S20:", bubble_sort(arr.copy()))
# Bubble Sort, komşu elemanları karşılaştırıp gerekirse yer değiştirerek diziyi sıralar.
# İç içe döngü kullandığı için zaman karmaşıklığı O(n^2)’dir.
# Aynı dizi üzerinde çalıştığı ve sadece sabit sayıda değişken kullandığı için alan karmaşıklığı O(1)’dir.


# ==========================================================
# E) Üçgen Döngü (1+2+...+n) -> Yine O(n²)
# ==========================================================

# S21. i=1..n, j=1..i olacak şekilde iki döngü
# İşlem sayısı: 1 + 2 + ... + n = n(n+1)/2
# Time: O(n^2), Space: O(1)
def triangular_loop_count(n):
    count = 0  # Toplam işlem sayısını tutar

    for i in range(1, n + 1):  # i, 1'den n'e kadar gider
        for j in range(1, i + 1):  # j, her i için 1'den i'ye kadar gider
            count += 1  # Her adımda 1 işlem say

    return count

n = 5
print("S21:", triangular_loop_count(n))
# Bu algoritmada iç döngü, dış döngünün her adımında sırasıyla 1, 2, 3, ..., n kez çalışır.
# Toplam işlem sayısı 1 + 2 + ... + n = n(n+1)/2 olur.
# Bu nedenle zaman karmaşıklığı O(n^2)’dir.
# Yalnızca sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# S22. Dizide her i için sadece i'ye kadar olan kısmı dolaş
# Time: O(n^2), Space: O(1)
def traverse_until_i(arr):
    count = 0  # Toplam işlem sayısını tutar

    for i in range(len(arr)):  # Dizinin tüm indekslerini gezer
        for j in range(i + 1):  # 0'dan i'ye kadar gider
            count += 1

    return count

arr = [10, 20, 30, 40, 50]
print("S22:", traverse_until_i(arr))
# Bu algoritmada dış döngü dizinin her elemanı için çalışır, iç döngü ise 0’dan i’ye kadar gider.
# Böylece toplam işlem sayısı 1 + 2 + ... + n şeklinde büyür.
# Bu nedenle zaman karmaşıklığı O(n^2)’dir.
# Yalnızca sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# ==========================================================
# F) O(log n) – Yarıya Bölme
# ==========================================================

# S23. Sıralı dizide binary search ile arama
# Time: O(log n), Space: O(1)
def binary_search(arr, target):
    left = 0  # Sol sınır
    right = len(arr) - 1  # Sağ sınır

    # Arama aralığı bitmediği sürece devam et
    while left <= right:
        mid = (left + right) // 2  # Orta indeksi bul

        if arr[mid] == target:
            return mid  # Bulunduysa indeks döndür
        elif arr[mid] < target:
            left = mid + 1  # Sağ yarıda ara
        else:
            right = mid - 1  # Sol yarıda ara

    return -1  # Bulunamadı

arr = [2, 4, 6, 8, 10, 12, 14]
print("S23:", binary_search(arr, 10))
print("S23:", binary_search(arr, 5))
# Binary Search, sıralı dizide orta elemanı kontrol ederek arama alanını her adımda yarıya indirir.
# Bu nedenle zaman karmaşıklığı O(log n)’dir.
# İteratif yazıldığı ve ek veri yapısı kullanılmadığı için alan karmaşıklığı O(1)’dir.


# S24. n'i 2'ye bölerek 1 olana kadar kaç adım sürer?
# Time: O(log n), Space: O(1)
def divide_until_one(n):
    steps = 0  # Kaç bölme yapıldığını tutar

    while n > 1:  # Sayı 1'den büyükse devam et
        n = n // 2  # Sayıyı yarıya indir
        steps += 1  # Adımı say

    return steps


print("S24:", divide_until_one(32))
# Bu algoritmada sayı her adımda 2’ye bölünür.
# Bu nedenle işlem sayısı logaritmik olarak artar ve zaman karmaşıklığı O(log n)’dir.
# Sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# S25. i = 1'den başlayıp her seferinde i = i*2 yap
# Time: O(log n), Space: O(1)
def multiply_by_two_loop(n):
    i = 1  # Başlangıç değeri
    steps = 0  # Kaç tur döndüğünü sayar

    while i <= n:  # i, n'den küçük/eşit olduğu sürece devam et
        i = i * 2  # Her turda 2 katına çıkar
        steps += 1  # Tur sayısını artır

    return steps

print("S25:", multiply_by_two_loop(32))
# Bu algoritmada değişken her adımda 2 katına çıktığı için döngü sayısı logaritmik artar.
# Bu nedenle zaman karmaşıklığı O(log n)’dir.
# Sabit sayıda değişken kullanıldığı için alan karmaşıklığı O(1)’dir.


# ==========================================================
# G) O(n log n) – n defa log n'lik iş
# ==========================================================

# S26. Her eleman için başka bir dizide binary search yap
# Time: O(n log m), Space: O(n)
def search_each_element(arr1, arr2):
    results = {}  # Her eleman bulundu mu bilgisini tutar

    for x in arr1:  # arr1 içindeki her elemanı tek tek al
        idx = binary_search(arr2, x)  # x elemanını arr2 içinde binary search ile ara
        results[x] = (idx != -1)  # Sonuç -1 değilse bulundu demektir

    return results

arr1 = [3, 7, 10, 20]
arr2 = [1, 3, 5, 7, 9, 10, 15]
print("S26:", search_each_element(arr1, arr2))
# Bu algoritmada birinci dizinin her elemanı için ikinci dizide binary search yapılır.
# Dış döngü n kez, her binary search ise log m kadar sürdüğü için zaman karmaşıklığı O(n log m)’dir.
# Eğer iki dizinin boyutu benzer kabul edilirse bu ifade O(n log n) şeklinde de yazılabilir.
# Sonuçlar sözlükte tutulduğu için alan karmaşıklığı O(n)’dir.


# S27. Merge Sort benzeri böl-fethet sıralama
# Time: O(n log n), Space: O(n)
def merge_sort(arr):
    # Eğer dizide 0 veya 1 eleman varsa zaten sıralıdır.
    if len(arr) <= 1:
        return arr

    # Diziyi iki parçaya böl
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # Sol yarıyı sırala
    right = merge_sort(arr[mid:])  # Sağ yarıyı sırala

    # Sıralanmış iki parçayı birleştir
    return merge(left, right)

def merge(left, right):
    result = []  # Birleştirilmiş sıralı sonucu tutacak liste
    i = 0  # Sol dizi indeksi
    j = 0  # Sağ dizi indeksi

    # İki dizide de eleman olduğu sürece karşılaştır
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Sol dizide kalan elemanları ekle
    while i < len(left):
        result.append(left[i])
        i += 1

    # Sağ dizide kalan elemanları ekle
    while j < len(right):
        result.append(right[j])
        j += 1

    return result

arr = [38, 27, 43, 3, 9, 82, 10]
print("S27:", merge_sort(arr))
# Bu algoritma diziyi sürekli iki parçaya bölerek sıralar ve ardından sıralı parçaları birleştirir.
# Bölme işlemi log n seviyede gerçekleşir, her seviyede toplam n eleman işlenir.
# Bu nedenle zaman karmaşıklığı O(n log n)’dir.
# Birleştirme sırasında ek liste kullanıldığı için alan karmaşıklığı O(n)’dir.


# ==========================================================
# H) Hash / Map / Set ile hız–bellek takası
# ==========================================================

# S28. Dizide tekrar var mı? (Set kullanarak)
# Time: O(n) ortalama, Space: O(n)
def has_duplicate_with_set(arr):
    seen = set()  # Daha önce görülen elemanları tutar

    for x in arr:  # Dizideki her elemanı gezer
        if x in seen:  # Eleman daha önce görüldüyse tekrar vardır
            return True
        seen.add(x)  # İlk kez görülüyorsa kümeye eklenir

    return False  # Hiç tekrar eden eleman yoksa

arr = [1, 2, 3, 2]
print("S28:", has_duplicate_with_set(arr))
arr = [1, 2, 3, 4]
print("S28:", has_duplicate_with_set(arr))
# Bu algoritmada dizideki elemanlar tek tek gezilir ve her eleman bir kümede tutulur.
# Eğer bir eleman kümeye daha önce eklenmişse tekrar ettiği anlaşılır ve True döndürülür.
# Kümede arama ve ekleme işlemleri ortalama O(1) sürdüğü için zaman karmaşıklığı O(n)’dir.
# Görülen elemanlar kümede saklandığı için alan karmaşıklığı O(n)’dir.


# S29. Dizide her elemanın kaç kez geçtiğini bul
# Time: O(n) ortalama, Space: O(n)
def frequency_table(arr):
    freq = {}  # Her elemanın frekansını tutar

    for x in arr:  # Dizideki her elemanı gezer
        if x in freq:
            freq[x] += 1  # Daha önce varsa sayıyı artır
        else:
            freq[x] = 1  # İlk kez görülüyorsa 1 yap

    return freq

arr = [1, 2, 2, 3, 3, 3, 4]
print("S29:", frequency_table(arr))
# Bu algoritmada dizideki elemanlar tek tek gezilir ve her elemanın kaç kez geçtiği bir sözlükte tutulur.
# Her eleman için sözlükte kontrol ve güncelleme işlemi yapılır.
# Sözlük işlemleri ortalama O(1) sürdüğü için zaman karmaşıklığı O(n)’dir.
# Elemanların frekansları sözlükte saklandığı için alan karmaşıklığı O(n)’dir.


# S30. İki dizinin kesişimini bul
# Time: O(n + m) ortalama, Space: O(n + m)
def intersection(arr1, arr2):
    set1 = set(arr1)  # İlk diziyi kümeye çevir
    set2 = set(arr2)  # İkinci diziyi kümeye çevir

    return list(set1 & set2)  # Ortak elemanları liste olarak döndür

arr1 = [1, 2, 3, 4]
arr2 = [3, 4, 5, 6]
print("S30:", intersection(arr1, arr2))
# Bu algoritmada iki dizi önce kümeye çevrilir, sonra kümelerin ortak elemanları bulunur.
# Kümeye çevirme işlemleri toplamda O(n + m), kesişim alma işlemi de O(min(n, m)) civarındadır.
# Bu nedenle genel zaman karmaşıklığı O(n + m)’dir.
# İki ayrı küme oluşturulduğu için alan karmaşıklığı O(n + m)’dir.


# ==========================================================
# I) Recursion (Stack Space'i unutma)
# ==========================================================

# S31. Faktöriyel rekürsif
# Time: O(n), Space: O(n)
def factorial_recursive(n):
    if n == 0 or n == 1:  # Temel durum
        return 1

    return n * factorial_recursive(n - 1)

print("S31:", factorial_recursive(5))
# Bu algoritmada faktöriyel recursive (özyinelemeli) şekilde hesaplanır.
# Her çağrıda n bir azaltılır ve 1’e kadar gidilir.
# Bu nedenle toplam çağrı sayısı n olduğu için zaman karmaşıklığı O(n)’dir.
# Recursive çağrılar call stack üzerinde tutulduğu için alan karmaşıklığı O(n)’dir.


# S32. Fibonacci'yi saf rekürsiyonla hesapla
# Time: O(2^n), Space: O(n)
def fibonacci_recursive(n):
    if n <= 1:  # Temel durum
        return n

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

print("S32:", fibonacci_recursive(6))
# Bu algoritmada Fibonacci sayısı recursive (özyinelemeli) şekilde hesaplanır.
# Her çağrıda fonksiyon iki yeni recursive çağrı yapar: n-1 ve n-2.
# Bu nedenle aynı değerler tekrar tekrar hesaplanır ve zaman karmaşıklığı O(2^n)’dir.
# Recursive çağrılar call stack üzerinde tutulduğu için alan karmaşıklığı O(n)’dir.


# S33. Binary search'i rekürsif yaz
# Time: O(log n), Space: O(log n)
def recursive_binary_search(arr, target, left, right):
    if left > right:  # Arama aralığı bittiyse bulunamadı
        return -1

    mid = (left + right) // 2  # Ortadaki indeks

    if arr[mid] == target:
        return mid  # Bulundu
    elif arr[mid] < target:
        return recursive_binary_search(arr, target, mid + 1, right)  # Sağ yarı
    else:
        return recursive_binary_search(arr, target, left, mid - 1)  # Sol yarı

arr = [2, 4, 6, 8, 10, 12, 14]
print("S33:", recursive_binary_search(arr, 12, 0, len(arr) - 1))
print("S33:", recursive_binary_search(arr, 5, 0, len(arr) - 1))
# Bu algoritmada sıralı dizide arama işlemi recursive binary search ile yapılır.
# Her adımda arama alanı ikiye bölünür ve sadece ilgili yarıda aramaya devam edilir.
# Bu nedenle zaman karmaşıklığı O(log n)’dir.
# Recursive çağrılar call stack üzerinde tutulduğu için alan karmaşıklığı O(log n)’dir.