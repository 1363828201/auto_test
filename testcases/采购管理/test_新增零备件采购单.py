from testcases import *


def test_新增零备件采购单(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_新增订单.新增订单(物料类别="零备件采购", 供应商="外协测试A", 采购类型="普通采购订单")


