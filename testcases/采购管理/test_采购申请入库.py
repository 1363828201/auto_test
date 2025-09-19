from testcases import *


def test_采购品检记录退货(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_待入库列表.申请入库()

