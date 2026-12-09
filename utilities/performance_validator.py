class PerformanceValidator:
    @staticmethod
    def validate_response_time(milliseconds,threshold=3000):
        assert milliseconds < threshold