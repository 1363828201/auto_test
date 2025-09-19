from testcases import *


def test_采购检验_合格(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_待品检.检验_合格()

def test_采购检验_退货_特采_合格(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_待品检.检验_退货_特采_合格()

