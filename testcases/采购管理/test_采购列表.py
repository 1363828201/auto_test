from testcases import *


def test_采购列表(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_订单列表.进行中列表("采购申请单号")

