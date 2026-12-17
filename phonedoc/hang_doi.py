"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng máy chờ kiểm tra của cửa hàng PhoneDoc.

Máy đến trước được kiểm tra trước. Mỗi phần tử trong hàng là mã bảo hành (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (máy sắp được kiểm tra)
        self.tail = None    # node cuối hàng (máy vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        newNode = Node(value)

        if self.is_empty():
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode

        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self._size -= 1

        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Máy có mã bảo hành value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        prev = None
        current = self.head

        # Tìm node đầu tiên có giá trị value
        while current is not None and current.value != value:
            prev = current
            current = current.next

        # Không tìm thấy (kể cả hàng rỗng)
        if current is None:
            return False

        # Gỡ node ra khỏi danh sách
        if prev is None:           # node cần bỏ là head
            self.head = current.next
        else:                      # node ở giữa hoặc cuối
            prev.next = current.next

        # Nếu bỏ đúng node cuối thì tail lùi về prev
        # (nếu là máy duy nhất thì prev = None => tail = None)
        if current is self.tail:
            self.tail = prev

        self._size -= 1
        return True 
