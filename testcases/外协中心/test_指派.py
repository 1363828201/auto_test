from testcases import *


def test_指派(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.外协中心_订单指派.指派(供应商="虚拟1-仅接收")

