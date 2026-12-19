"""Consolidated k6 1M-Citizen Load Loop & 90% Zabbix Circuit-Breaker."""


def evaluate_telemetry_circuit_breaker(cpu_pct: float, ram_pct: float) -> dict:
    tripped = (cpu_pct >= 90) or (ram_pct >= 90)
    return {"safe_to_continue": not tripped, "circuit_breaker_tripped": tripped}
