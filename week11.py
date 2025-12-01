# week 11 : selection_sort insertion_sort
from turtle import left


def insertion_sort(arr):
    # bir array var elimizde, ikinci değer ile ilkini karşılaştıracağız. sonra üçüncüyle ikinciyi, sonra ilkini.
    # yani iki döngüye ihtiyacımız var. biri hangi değeri karşılaştıracağımızı takip etmek için
    # diğeri de karşılaştıracağımız değeri neyle karşılaştıracağımızı takip etmek için
    for i in range(1, len(arr)): ## i 1'den başlıyor çünkü arrayin en başındaki yani 0 indeksindeki değeri karşılaştıracak bir şey yok
        j = i - 1       # j değeri ikinci döngüyü takip etmek için. i değerinin bir öncekisiyle karşılaştıracağız ya her seferinde
        while j >= 0 and arr[i] < arr[j]: ## j 0'dan küçük olamayacağı için j >= 0 olduğu sürece çalışacak kod
        ## bir de sıralama yaptığımız için sağdaki soldakinden küçük olduğu sürece, yani yer değiştirmeleri gerektiği sürece çalışacak
            arr[j], arr[i] = arr[i], arr[j] ## iki değerin yerini değiştirdik, swap ettik bu kodla. i j'nin yerine j i'nin yerine geçti
            j -= 1 # bunu açıklamaya üşendim

        ##bitti. bu kadarcık
        ## çalışıyo ama aynı değerden birden çok kez yazınca patladı. hocanın yaptığından farklı yaptım j = i kısmını.
        # orayı düzeltip kontrol edebilirim

arr = [20, 10, 40, 30]
insertion_sort(arr)
print(arr)


def selection_sort(arr):
    ## iki döngü yine. ilki en baştan başlıyor, sondan bir önceye kadar ilerliyor
    # ikinci döngü "ilk döngü + 1"den başlıyor, en sona kadar gidiyor
    # min diye bir şey atıyoruz, tüm arrayi dolaşıp en küçüğü bulup yerleştiriyoruz
    for i in range(len(arr) - 1):
        minn_index = i ## min değerini de tutabilirdik ama indeksi tutmak daha işimize gelir çünkü swap ederken index kullanıyoruz
        for j in range(i+1, len(arr)):
            if arr[j] < arr[minn_index]:
                minn_index = j ## j'deki değer daha küçükse yeni min değerinin indeksi o oluyo
        arr[i], arr[minn_index] = arr[minn_index], arr[i] ## min'le i'yi değiştirdik

arr = [20, 10, 40, 30, 20]
selection_sort(arr)
print(arr)


def merge_sort(arr):
    if len(arr) > 1:
        left = arr[:len(arr)//2] #left array
        right = arr[len(arr)//2:]
        #recursion
        merge_sort(left)
        merge_sort(right)
        i=0 #left array index
        j=0 #right array index
        k=0 #merged array index
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

arr = [20, 10, 40, 30]
merge_sort(arr)
print(arr)

def quick_sort(arr, left, right):
    if left<right:
        partition_pos = partition(arr, left, right)
        quick_sort(arr, left, partition_pos-1)
        quick_sort(arr, partition_pos+1, right)

def partition(arr, left, right):
    i = left
    j = right-1
    pivot = arr[right]
    while i<j:
        while i<right and arr[i] < pivot:
            i+=1
        while j>left and arr[j] >= pivot:
            j-=1
        if i<j:
            arr[i], arr[j] = arr[j], arr[i]
    if arr[j] > pivot:
        arr[i], arr[right] = arr[right], arr[i]
    return i

arr = [20, 10, 40, 30, 20]
quick_sort(arr, 0, len(arr)-1)
print(arr)