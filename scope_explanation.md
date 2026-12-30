# Python-da Local və Global Scope

## 1. Local Scope

Local dəyişən funksiya daxilində yaradılır və yalnız həmin funksiyanın daxilində istifadə edilə bilər.

```python
def calculate():
    number = 10
    print(number)

calculate()
```

Burada `number` local dəyişəndir. Çünki funksiya daxilində yaradılıb.

## 2. Global Scope

Global dəyişən funksiyadan kənarda yaradılır və proqramın müxtəlif hissələrində istifadə edilə bilər.

```python
number = 20

def show_number():
    print(number)

show_number()
```

Burada `number` global dəyişəndir. Çünki funksiya xaricində yaradılıb.

## 3. Global və Local dəyişənlərin fərqi

```python
number = 20

def example():
    number = 10
    print("Local:", number)

example()
print("Global:", number)
```

Nəticə:

```text
Local: 10
Global: 20
```

Funksiya daxilində yaradılan `number` local dəyişəndir və global dəyişəni dəyişdirmir.

## Conclusion

Local dəyişənlər yalnız yaradıldıqları funksiyanın daxilində istifadə olunur. Global dəyişənlər isə funksiyalardan kənarda yaradılır və proqramın müxtəlif hissələrindən əldə edilə bilər. Kodun daha anlaşıqlı və idarəolunan olması üçün mümkün olduqda local dəyişənlərdən istifadə etmək daha məqsədəuyğundur.