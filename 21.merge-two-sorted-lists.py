# === Study ===
# date: 2026-11-26
#
# @lc app=leetcode id=21 lang=python3
#
# [21] Merge Two Sorted Lists
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        """ 
        目的：二つのリストを先頭から見ていき、一つのリストとして昇順に並べる。
        1. まず、ListNodeを新たに作成(list_new)したあと、二つのリストの先頭の値を比べる。
        2. 小さい方の値をlist_newの先頭に据えた後、据えた値を持つlistNodeを次に進める。
        3. 二つのリストのそれぞれでvalとして持つ値を比べ、値が小さい方をlist_newに据えて、据えた方のリストとlist_newを次に進める。
        4. 3を両方のリストのnextがNoneになるまで繰り返す。
        5. list_newを返す。
        (ここまでで8分)
        """
        list_new = ListNode()
        head = list_new
        while (list1 is not None) and (list2 is not None):
            if list1.val <= list2.val:
                list_new.next = ListNode(list1.val)
                list1 = list1.next
            else:
                list_new.next = ListNode(list2.val)
                list2 = list2.next
            list_new = list_new.next
        if list1 is not None:
            list_new.next = list1
        elif list2 is not None:
            list_new.next = list2
        return head.next
    # 初回回答：20分弱
    # 最終回答：1時間くらい
# @lc code=end

# 初回作成
# class Solution:
#     def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
#         """ 
#         目的：二つのリストを先頭から見ていき、一つのリストとして昇順に並べる。
#         1. まず、ListNodeを新たに作成(list_new)したあと、二つのリストの先頭の値を比べる。
#         2. 小さい方の値をlist_newの先頭に据えた後、据えた値を持つlistNodeを次に進める。
#         3. 二つのリストのそれぞれでvalとして持つ値を比べ、値が小さい方をlist_newに据えて、据えた方のリストとlist_newを次に進める。
#         4. 3を両方のリストのnextがNoneになるまで繰り返す。
#         5. list_newを返す。
#         (ここまでで8分)
#         """
#         list_new = ListNode()
#         while list1.next != None or list2.next == None:
#             if list1.val <= list2.val:
#                 list_new.val = list1.val
#                 list_new = list_new.next
#                 list1 = list1.next
#             else:
#                 list_new.val = list2.val
#                 list_new = list_new.next
#                 list2 = list2.next
#         return list_new
#     # ここまでで20分弱

