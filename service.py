from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_catch(
    db: Session, resources: ResourceManager, raw_data: schemas.PostCatch
):
    keys: str = raw_data.keys
    keys1: str = raw_data.keys1

    # Cache Set Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_20571ecf6cb84afda5d7e23dc1ce9243"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            set_response = await client.post(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}",
                headers=await resources.get_platform_auth_headers(),
                json={"value": keys1, "metadata": {}},
            )

        if set_response.status_code in [200, 201]:
            response_data = set_response.json()
            set_return = {
                "success": True,
                "key": keys,
                "value": keys1,
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size", len(str(keys1).encode("utf-8"))),
                "metadata": response_data.get("metadata", {}),
            }
        else:
            set_return = {
                "success": False,
                "error": f"HTTP {set_response.status_code}: {set_response.text}",
                "key": keys,
            }
    except Exception as e:
        set_return = {"success": False, "error": str(e), "key": keys}

    # Cache List Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_20571ecf6cb84afda5d7e23dc1ce9243"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            list_response = await client.get(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys",
                headers=await resources.get_platform_auth_headers(),
                params={"pattern": "*", "page": 1, "page_size": 100},
            )

        if list_response.status_code == 200:
            response_data = list_response.json()
            list = {
                "success": True,
                "keys": response_data.get("keys", []),
                "total_count": response_data.get("total_count", 0),
                "page": 1,
                "page_size": 100,
                "total_pages": response_data.get("total_pages", 0),
                "pattern": "*",
            }
        else:
            list = {
                "success": False,
                "error": f"HTTP {list_response.status_code}: {list_response.text}",
                "keys": [],
                "pattern": "*",
            }
    except Exception as e:
        list = {"success": False, "error": str(e), "keys": [], "pattern": "*"}

    # Cache Expire Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_20571ecf6cb84afda5d7e23dc1ce9243"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            expire_response = await client.post(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}/expire",
                headers=await resources.get_platform_auth_headers(),
                json={"ttl": 10},
            )

        if expire_response.status_code == 200:
            response_data = expire_response.json()
            cache_expire = {
                "success": True,
                "key": keys,
                "ttl": 10,
                "exists": response_data.get("exists", True),
                "expire_set": response_data.get("expire_set", True),
            }
        elif expire_response.status_code == 404:
            cache_expire = {
                "success": True,
                "key": keys,
                "ttl": 10,
                "exists": False,
                "expire_set": False,
            }
        else:
            cache_expire = {
                "success": False,
                "error": f"HTTP {expire_response.status_code}: {expire_response.text}",
                "key": keys,
                "exists": False,
            }
    except Exception as e:
        cache_expire = {"success": False, "error": str(e), "key": keys, "exists": False}

    # Cache Delete Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_20571ecf6cb84afda5d7e23dc1ce9243"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            delete_response = await client.delete(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}",
                headers=await resources.get_platform_auth_headers(),
            )

        if delete_response.status_code in [200, 204]:
            response_data = delete_response.json() if delete_response.content else {}
            cache_delete = {
                "success": True,
                "key": keys,
                "existed": response_data.get("existed", True),
                "deleted": True,
            }
        elif delete_response.status_code == 404:
            cache_delete = {
                "success": True,
                "key": keys,
                "existed": False,
                "deleted": False,
            }
        else:
            cache_delete = {
                "success": False,
                "error": f"HTTP {delete_response.status_code}: {delete_response.text}",
                "key": keys,
                "deleted": False,
            }
    except Exception as e:
        cache_delete = {
            "success": False,
            "error": str(e),
            "key": keys,
            "deleted": False,
        }

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"list": list, "set_return": set_return, "cache_delete": cache_delete},
    }
    return res
