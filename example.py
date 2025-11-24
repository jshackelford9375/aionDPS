"""
Example script demonstrating how to use the combat parser
"""

from combat_parser import CombatLogParser

# Sample combat log entries from the game
sample_logs = [
    "4,772 |Critical| damage.",
    "Used Pyroclasm against Highland Sylphen and dealt 5,490 [Critical] damage.",
    "Used Fire Mark against Highland Sylphen and dealt 3,734 [Critical] damage.",
    "Used Blaze against Highland Sylphen and dealt 6,502 damage.",
    "Dealt additional damage of 138 to Highland Sylphen.",
    "Dealt additional damage of 138 to Highland Sylphen.",
]

def main():
    # Create parser instance
    parser = CombatLogParser()
    
    # Parse the combat logs
    print("Parsing combat logs...\n")
    for log_line in sample_logs:
        event = parser.parse_line(log_line)
        if event:
            crit_marker = "[CRIT]" if event.is_critical else ""
            print(f"  {event.skill_name:20} -> {event.target:20} : {event.damage:>6} {crit_marker}")
    
    # Get statistics
    print("\n" + "="*60)
    print("COMBAT STATISTICS")
    print("="*60)
    
    summary = parser.get_summary()
    
    print(f"\nTotal Damage:    {summary['total_damage']:,}")
    print(f"Total Hits:      {summary['total_hits']}")
    print(f"Critical Hits:   {summary['critical_hits']}")
    print(f"Crit Rate:       {summary['crit_rate']:.1f}%")
    print(f"Average Damage:  {summary['average_damage']:.1f}")
    print(f"Combat Duration: {summary['duration']:.1f}s")
    print(f"DPS:             {summary['dps']:.1f}")
    
    print("\n" + "-"*60)
    print("SKILL BREAKDOWN")
    print("-"*60)
    
    # Sort skills by damage
    sorted_skills = sorted(summary['skill_breakdown'].items(), 
                          key=lambda x: x[1], reverse=True)
    
    for skill, damage in sorted_skills:
        hits = parser.stats.skill_hits[skill]
        crits = parser.stats.skill_crits[skill]
        avg = damage / hits if hits > 0 else 0
        percent = (damage / summary['total_damage'] * 100) if summary['total_damage'] > 0 else 0
        
        print(f"{skill:25} {damage:>7,} dmg ({hits:>2} hits, {crits:>2} crits) "
              f"Avg: {avg:>6.1f}  [{percent:>5.1f}%]")

if __name__ == "__main__":
    main()
