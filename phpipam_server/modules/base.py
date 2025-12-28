"""Base module for phpIPAM API operations."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

if TYPE_CHECKING:
    from ..api_client import PhpipamClient


class BaseModule:
    """Base class for phpIPAM API modules."""

    def __init__(self, client: "PhpipamClient"):
        """Initialize module with API client.

        Args:
            client: PhpipamClient instance
        """
        self.client = client

    def _format_response(
        self, data: Any, truncated: bool = False, limit: Optional[int] = None
    ) -> str:
        """Format API response data into readable string.

        Args:
            data: Response data
            truncated: Whether results were truncated
            limit: Limit applied to results

        Returns:
            Formatted string representation
        """
        if isinstance(data, str):
            return data

        if isinstance(data, dict):
            if data.get("success") is False:
                return f"Error: {data.get('message', 'Unknown error')}"

        return str(data)

    def _apply_limit(
        self, items: List[Any], limit: int, max_limit: int = 100
    ) -> tuple[List[Any], bool]:
        """Apply result limiting with truncation tracking.

        Args:
            items: List of items to limit
            limit: Requested limit
            max_limit: Maximum allowed limit

        Returns:
            Tuple of (limited_items, truncated_flag)
        """
        actual_limit = min(limit, max_limit)
        truncated = len(items) > actual_limit
        return items[:actual_limit], truncated

    def _filter_fields(
        self, data: Any, include: Optional[List[str]] = None, exclude: Optional[List[str]] = None
    ) -> Any:
        """Filter fields in response data.

        Args:
            data: Data to filter (dict or list of dicts)
            include: Fields to include (None = all)
            exclude: Fields to exclude

        Returns:
            Filtered data
        """
        if not isinstance(data, (dict, list)):
            return data

        def filter_item(item: Dict[str, Any]) -> Dict[str, Any]:
            if not isinstance(item, dict):
                return item

            if include:
                return {k: v for k, v in item.items() if k in include}
            if exclude:
                return {k: v for k, v in item.items() if k not in exclude}
            return item

        if isinstance(data, list):
            return [filter_item(item) for item in data]
        return filter_item(data)
