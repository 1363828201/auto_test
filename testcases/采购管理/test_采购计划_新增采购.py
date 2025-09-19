from testcases import *


def test_采购计划_新增采购(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_采购计划.新增采购(数量=1, 订单数量="100", 交货日期="30")

