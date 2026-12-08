"""A small pagination exercise based on an earlier Codewars attempt."""


class PaginationHelper:
    def __init__(self, collection, items_per_page):
        if isinstance(items_per_page, bool) or not isinstance(items_per_page, int):
            raise TypeError('items_per_page must be an integer')
        if items_per_page <= 0:
            raise ValueError('items_per_page must be greater than zero')
        self.collection = tuple(collection)
        self.items_per_page = items_per_page

    def item_count(self):
        return len(self.collection)

    def page_count(self):
        return (self.item_count() + self.items_per_page - 1) // self.items_per_page

    def page_item_count(self, page_index):
        self._validate_index(page_index)
        if page_index < 0 or page_index >= self.page_count():
            return -1
        start = page_index * self.items_per_page
        return min(self.items_per_page, self.item_count() - start)

    def page_index(self, item_index):
        self._validate_index(item_index)
        if item_index < 0 or item_index >= self.item_count():
            return -1
        return item_index // self.items_per_page

    @staticmethod
    def _validate_index(index):
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError('index must be an integer')
