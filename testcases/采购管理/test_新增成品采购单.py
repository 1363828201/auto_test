from testcases import *


def test_新增零备件采购单(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_新增订单.新增订单_不自动下发(数量=2, 物料类别="成品采购", 供应商="外协测试A", 采购类型="第三方收货订单", 对应公司="外协测试A")


