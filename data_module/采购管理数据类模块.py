from data_module import *
from dataclasses import dataclass


@dataclass
class 采购管理数据类_新建采购计划单(As_dict):
    计划单号: str = "auto计划单号_时间戳"
    采购类型: str = ""
    对应公司: str = ""


@dataclass
class 采购管理数据类_提交审批表格填写(As_dict):
    物料类别: str = ""
    选择供应商: str = ""
    单价: str = ""
    优惠金额: str = ""
    计划交货日期: str = ""
    后缀: int = ""


@dataclass
class 采购管理数据类_新建采购单(As_dict):
    采购订单号: str = "auto采购单_时间戳"
    采购内容: str = "auto采购内容"
    物料类别: str = ""
    采购来源: str = ""
    供应商: str = ""
    采购类型: str = ""
    对应公司: str = ""


@dataclass
class 采购管理数据类_明细(As_dict):
    订单数量: str = "100"
    交货日期: str = "30"
    后缀: int = ""








