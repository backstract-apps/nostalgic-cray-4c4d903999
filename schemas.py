from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class OrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: float
    customization_note: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: float
    customization_note: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    category: Optional[str]=None
    material: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    images: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    category: Optional[str]=None
    material: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    images: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromoCodes(BaseModel):
    code: str
    discount_percent: Optional[Union[int, float]]=None
    expires_at_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPromoCodes(BaseModel):
    code: str
    discount_percent: Optional[Union[int, float]]=None
    expires_at_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PurchaseOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: float
    shipping_address: Optional[str]=None
    payment_status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPurchaseOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: float
    shipping_address: Optional[str]=None
    payment_status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Wishlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWishlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPurchaseOrders(BaseModel):
    user_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Any = Field(...)
    shipping_address: Optional[str]=None
    payment_status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchaseOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Any = Field(...)
    shipping_address: Optional[str]=None
    payment_status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    category: Optional[str]=None
    material: Optional[str]=None
    stock_quantity: Optional[int]=None
    images: Optional[str]=None
    is_featured: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    category: Optional[str]=None
    material: Optional[str]=None
    stock_quantity: Optional[int]=None
    images: Optional[str]=None
    is_featured: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Any = Field(...)
    customization_note: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Any = Field(...)
    customization_note: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWishlists(BaseModel):
    user_id: Optional[int]=None
    product_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishlistsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    product_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    full_name: Optional[str]=None
    phone: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromoCodes(BaseModel):
    code: str = Field(..., max_length=50)
    discount_percent: Optional[Union[int, float]]=None
    expires_at_dt: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromoCodesId(BaseModel):
    id: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    discount_percent: Optional[Union[int, float]]=None
    expires_at_dt: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for get_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for get_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
