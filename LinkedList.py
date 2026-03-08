# Linked List'te her eleman "node" olarak tutulur.
# Her node:
# - bir data (veri)
# - bir next (sonraki node'u gösteren referans)
# içerir.
#
# Örnek görünüm:
# head -> [10|next] -> [20|next] -> [30|None]
#
# ==========================================================


# ==========================================================
# 1) NODE NEDİR?
# ==========================================================
class Node:
    def __init__(self, data):
        # Node içindeki gerçek veri
        self.data = data

        # Sonraki node'u gösterecek referans
        # Başlangıçta sonraki node bilinmediği için None verilir
        self.next = None


# ==========================================================
# 2) NODE'LARI ELLE OLUŞTURMA VE BAĞLAMA
# ==========================================================
print("\n========== 1) NODE'LARI ELLE OLUŞTURMA ==========")

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

# Şu an node'lar ayrı ayrı duruyor:
# n1 = [10 | None]
# n2 = [20 | None]
# n3 = [30 | None]

print("n1.data =", n1.data)
print("n2.data =", n2.data)
print("n3.data =", n3.data)

# Şimdi bunları birbirine bağlayalım:
# 10 -> 20 -> 30
n1.next = n2
n2.next = n3

# Head, listenin ilk elemanını gösterir
head = n1

print("\n========== 2) HEAD MANTIĞI ==========")
print("head.data =", head.data)                # 10
print("head.next.data =", head.next.data)      # 20
print("head.next.next.data =", head.next.next.data)  # 30

# Burada yapı şudur:
# head -> 10 -> 20 -> 30 -> None


# ==========================================================
# 3) LISTEYI DOLAŞMA (TRAVERSAL)
# ==========================================================
print("\n========== 3) LİSTEYİ DOLAŞMA ==========")

current = head

# Listeyi gezmek için:
# current = head ile başlanır
# current None olmadığı sürece devam edilir
# her turda current = current.next yapılır
while current is not None:
    print(current.data, end=" ")
    current = current.next
print()

# Time Complexity:
# n node varsa hepsi bir kez gezildiği için O(n)
# Space Complexity:
# Sadece current değişkeni kullanıldığı için O(1)


# ==========================================================
# 4) LINKED LIST CLASS
# ==========================================================

# Şimdi işi daha düzenli hale getireceğiz.
# Tek tek n1, n2, n3 ile uğraşmak yerine bir LinkedList sınıfı yazacağız.
#
# Bu sınıf içinde sadece head tutulur.
# Geri kalan node'lara head üzerinden ulaşılır.
#
# ==========================================================
class LinkedList:
    def __init__(self):
        # Başlangıçta liste boştur.
        # Boş bir listede head = None olur.
        self.head = None

    # ------------------------------------------------------
    # print_list()
    # Listeyi baştan sona yazdırır
    # Time: O(n)
    # Space: O(1)
    # ------------------------------------------------------
    def print_list(self):
        if self.head is None:
            print("Liste boş.")
            return

        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # ------------------------------------------------------
    # prepend(data)
    # Listenin başına yeni eleman ekler
    #
    # Örnek:
    # Eski liste: 10 -> 20 -> 30
    # prepend(5)
    # Yeni liste: 5 -> 10 -> 20 -> 30
    #
    # Mantık:
    # 1) yeni node oluştur
    # 2) new_node.next = head
    # 3) head = new_node
    #
    # Time: O(1)
    # Space: O(1)
    # ------------------------------------------------------
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # ------------------------------------------------------
    # append(data)
    # Listenin sonuna yeni eleman ekler
    #
    # Örnek:
    # Eski liste: 10 -> 20 -> 30
    # append(40)
    # Yeni liste: 10 -> 20 -> 30 -> 40
    #
    # Mantık:
    # 1) yeni node oluştur
    # 2) eğer liste boşsa head = new_node
    # 3) değilse son node'a kadar git
    # 4) son node'un next'ine new_node bağla
    #
    # Time: O(n)   (çünkü sona kadar gitmek gerekir)
    # Space: O(1)
    # ------------------------------------------------------
    def append(self, data):
        new_node = Node(data)

        # Liste boşsa yeni node ilk node olur
        if self.head is None:
            self.head = new_node
            return

        # Son node'u bul
        current = self.head
        while current.next is not None:
            current = current.next

        # Son node'un next'i yeni node'u göstersin
        current.next = new_node

    # ------------------------------------------------------
    # length()
    # Listedeki node sayısını döndürür
    #
    # Time: O(n)
    # Space: O(1)
    # ------------------------------------------------------
    def length(self):
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count

    # ------------------------------------------------------
    # search(target)
    # Hedef değer listede var mı?
    #
    # Varsa True, yoksa False döndürür.
    #
    # Time: O(n)
    # Space: O(1)
    # ------------------------------------------------------
    def search(self, target):
        current = self.head

        while current is not None:
            if current.data == target:
                return True
            current = current.next

        return False

    # ------------------------------------------------------
    # delete(target)
    # Listeden ilk bulunan target değerini siler.
    #
    # Örnek:
    # 10 -> 20 -> 30 -> 40
    # delete(20)
    # 10 -> 30 -> 40
    #
    # Mantık:
    # 1) Eğer liste boşsa işlem yok
    # 2) Eğer silinecek eleman head ise:
    #    head = head.next
    # 3) Değilse önceki node'u bul
    # 4) previous.next = current.next yap
    #
    # Time: O(n)
    # Space: O(1)
    # ------------------------------------------------------
    def delete(self, target):
        # Liste boşsa hiçbir şey silinemez
        if self.head is None:
            return False

        # Eğer silinecek node head ise
        if self.head.data == target:
            self.head = self.head.next
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.data == target:
                previous.next = current.next
                return True
            previous = current
            current = current.next

        # Hedef bulunamadı
        return False


# ==========================================================
# 5) LINKED LIST CLASS KULLANIMI
# ==========================================================
print("\n========== 4) LINKEDLIST CLASS KULLANIMI ==========")

ll = LinkedList()

print("\nBaşlangıç:")
ll.print_list()

# Sona ekleme
print("\nappend işlemleri:")
ll.append(10)
ll.append(20)
ll.append(30)
ll.print_list()

# Başa ekleme
print("\nprepend işlemleri:")
ll.prepend(5)
ll.prepend(1)
ll.print_list()

# Uzunluk
print("\nlength:")
print("Liste uzunluğu =", ll.length())

# Arama
print("\nsearch:")
print("20 var mı?", ll.search(20))
print("99 var mı?", ll.search(99))

# Silme
print("\ndelete:")
print("20 silindi mi?", ll.delete(20))
ll.print_list()

print("1 silindi mi?", ll.delete(1))
ll.print_list()

print("99 silindi mi?", ll.delete(99))
ll.print_list()


# ==========================================================
# 6) LINKED LIST İŞLEMLERİNİN KARMAŞIKLIKLARI
# ==========================================================
#
# Singly Linked List için temel complexity'ler:
#
# 1) Başa ekleme (prepend)
#    Time: O(1)
#    Çünkü head'in önüne direkt eklenir.
#
# 2) Sona ekleme (append)
#    Time: O(n)
#    Çünkü sona kadar gitmek gerekir.
#
# 3) Arama (search)
#    Time: O(n)
#    Çünkü hedefi bulmak için node'lar tek tek gezilir.
#
# 4) Silme (delete)
#    Time: O(n)
#    Çünkü silinecek node'u bulmak gerekir.
#
# 5) Uzunluk bulma (length)
#    Time: O(n)
#    Çünkü tüm node'lar sayılır.
#
# 6) İndeks ile erişim
#    Time: O(n)
#    Çünkü linked list'te arr[i] gibi direkt atlama yoktur.
#
# Space tarafında:
# Çoğu işlem sırasında ek veri yapısı oluşturulmadığı için yardımcı alan O(1)'dir.
#
# ==========================================================


# ==========================================================
# 7) ARRAY İLE LINKED LIST FARKI
# ==========================================================
#
# ARRAY
# - Bellekte genelde ardışık tutulur
# - İndeksle erişim hızlıdır: O(1)
# - Araya ekleme/silme pahalı olabilir
#
# LINKED LIST
# - Node'lar referanslarla bağlanır
# - İndeksle erişim yavaştır: O(n)
# - Başa ekleme çok kolaydır: O(1)
#
# ==========================================================


# ==========================================================
# KISA TANIM
# ==========================================================
#
# Linked List, elemanların node yapısı içinde tutulduğu doğrusal bir veri yapısıdır.
# Her node kendi verisini ve bir sonraki node'un referansını tutar.
# Listeye erişim head üzerinden yapılır.
# İndeksle doğrudan erişim olmadığı için arama ve belirli bir konuma ulaşma
# işlemleri genellikle O(n) zaman alır.
#
# ==========================================================
