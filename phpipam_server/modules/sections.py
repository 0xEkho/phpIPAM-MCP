"""Sections module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class SectionsModule(BaseModule):
    """Module for managing phpIPAM sections."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all sections.

        Args:
            include_fields: Specific fields to include in response
            show_all_fields: Include all fields in response

        Returns:
            API response with sections data
        """
        result = self.client.get("sections/")

        if not result.get("success"):
            return result

        sections = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "name", "description", "masterSection", "strictMode"]
            fields = include_fields or default_fields
            sections = self._filter_fields(sections, include=fields)

        result["data"] = sections
        return result

    def get_by_id(self, section_id: str) -> Dict[str, Any]:
        """Get section by ID.

        Args:
            section_id: Section ID

        Returns:
            API response with section data
        """
        return self.client.get(f"sections/{section_id}/")

    def get_subnets(
        self,
        section_id: str,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """Get all subnets in a section.

        Args:
            section_id: Section ID
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with subnets data
        """
        result = self.client.get(f"sections/{section_id}/subnets/")

        if not result.get("success"):
            return result

        subnets = result.get("data", [])

        if not show_all_fields:
            default_fields = [
                "id",
                "subnet",
                "mask",
                "description",
                "sectionId",
                "vlanId",
                "masterSubnetId",
            ]
            fields = include_fields or default_fields
            subnets = self._filter_fields(subnets, include=fields)

        result["data"] = subnets
        return result

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new section.

        Args:
            data: Section data (name, description, masterSection, permissions, strictMode, etc.)

        Returns:
            API response with created section ID
        """
        return self.client.post("sections/", data)

    def update(self, section_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a section.

        Args:
            section_id: Section ID
            data: Updated section data

        Returns:
            API response
        """
        data["id"] = section_id
        return self.client.patch(f"sections/{section_id}/", data)

    def delete(self, section_id: str) -> Dict[str, Any]:
        """Delete a section.

        Args:
            section_id: Section ID

        Returns:
            API response
        """
        return self.client.delete(f"sections/{section_id}/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for sections.

        Returns:
            API response with custom fields
        """
        return self.client.get("sections/custom_fields/")
