class PackageHashTable:
    def __init__(self, bucket_count=10):
        self.buckets = [[] for _ in range(bucket_count)]

    def insert(
        self,
        package_id,
        address,
        deadline,
        city,
        zip_code,
        weight,
        status="At Hub",
        delivery_time=None,
    ):
        record = (address, deadline, city, zip_code, weight, status, delivery_time)
        bucket = self.buckets[package_id % len(self.buckets)]

        for index, (stored_id, _) in enumerate(bucket):
            if stored_id == package_id:
                bucket[index] = (package_id, record)
                return

        bucket.append((package_id, record))

    def lookup(self, package_id):
        bucket = self.buckets[package_id % len(self.buckets)]

        for stored_id, record in bucket:
            if stored_id == package_id:
                return record

        return None