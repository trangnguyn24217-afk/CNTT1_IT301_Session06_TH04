class DrugArray:

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def get(self, i):
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        target = str(code).strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == target:
                return i
        return None

    def items(self):
        return [self._data[i] for i in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def _normalize_code(code):
    code = str(code).strip().upper()
    if len(code) != 5 or not code.startswith("LC") or not all(c in "0123456789" for c in code[2:]):
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    return code


def _parse_qty(qty_text):
    text = str(qty_text).strip()
    if not text or not all(c in "0123456789" for c in text) or int(text) <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return int(text)


def receive(shelf, code, name, qty_text):
    code = _normalize_code(code)
    qty = _parse_qty(qty_text)
    index = shelf.find(code)
    if index is not None:
        drug = shelf.get(index)
        drug[2] += qty
        return ("cộng", drug)
    name = str(name).strip()
    if not name:
        raise ValueError("Tên thuốc không được để trống")
    drug = [code, name, qty]
    shelf.append(drug)
    return ("thêm", drug)


def sell(shelf, code, qty_text):
    code = str(code).strip().upper()
    index = shelf.find(code)
    if index is None:
        raise ValueError(f"Không có thuốc {code}")
    qty = _parse_qty(qty_text)
    drug = shelf.get(index)
    if qty > drug[2]:
        raise ValueError(f"Không đủ hàng: còn {drug[2]} hộp")
    drug[2] -= qty
    return drug