"""Simulated product-control reporting automation and controls."""
reports=240
late_before=58
late_after=19
manual_hours_before=310
manual_hours_after=124
print(f"reports={reports} late_before={late_before} ({late_before/reports:.1%}) late_after={late_after} ({late_after/reports:.1%}) hours {manual_hours_before}->{manual_hours_after} saved={(manual_hours_before-manual_hours_after)/manual_hours_before:.1%}")
assert late_before==58 and late_after==19
