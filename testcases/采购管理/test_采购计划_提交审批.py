from testcases import *


def test_提交审批(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    # my_page_中模网.采购管理_采购计划.提交审批(采购类型="普通采购订单", 物料类别=None, 选择供应商="外协测试A", 单价="100.5", 优惠金额="10", 计划交货日期=None)
    my_page_中模网.采购管理_采购计划.提交审批(采购类型="普通采购订单", 物料类别="SKD11", 选择供应商="外协测试A", 单价="100.5", 优惠金额="10", 计划交货日期="30")

