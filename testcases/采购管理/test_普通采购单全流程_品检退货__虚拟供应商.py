from testcases import *


def test_普通采购单_新增_接收_发货_收货_品检_退货_入库_补货_补货入库(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_设置订单流程.收货_品检_入库()
    my_page_中模网.采购管理_设置采购审批流程.无审批确认()
    采购订单号 = my_page_中模网.采购管理_新增订单.新增订单(数量=1, 物料类别="成品采购", 供应商="虚拟1")
    my_page_中模网.page.bring_to_front()
    my_page_中模网.采购管理_收货列表.收货(采购订单号)
    my_page_中模网.采购管理_待品检.检验_退货_特采_合格(采购订单号)
    my_page_中模网.采购管理_品检记录.退货(采购订单号)
    my_page_中模网.采购管理_待入库列表.申请入库(采购订单号)
    my_page_中模网.采购管理_收货列表.收货(采购订单号)
    my_page_中模网.采购管理_待品检.检验_合格(采购订单号)
    my_page_中模网.采购管理_待入库列表.申请入库(采购订单号)
    my_page_中模网.page.close()




