"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    # Máy cuối (C) rời hàng
    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2

    # Thêm máy mới: nếu tail không được cập nhật, D sẽ bị mất
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]
    assert q.size() == 3


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")

    # Máy đầu (A) rời hàng
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B"]
    assert q.size() == 1

    # Máy được dequeue tiếp theo phải là B
    assert q.dequeue() == "B"
    assert q.is_empty()