import re
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class DamageEvent:
    """Represents a single damage event from the combat log"""
    timestamp: datetime
    skill_name: str
    target: str
    damage: int
    is_critical: bool
    
    
@dataclass
class CombatStats:
    """Stores combat statistics for analysis"""
    total_damage: int = 0
    total_hits: int = 0
    critical_hits: int = 0
    skill_damage: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    skill_hits: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    skill_crits: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    target_damage: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    events: List[DamageEvent] = field(default_factory=list)
    
    def add_event(self, event: DamageEvent):
        """Add a damage event and update statistics"""
        self.events.append(event)
        self.total_damage += event.damage
        self.total_hits += 1
        
        if event.is_critical:
            self.critical_hits += 1
            self.skill_crits[event.skill_name] += 1
            
        self.skill_damage[event.skill_name] += event.damage
        self.skill_hits[event.skill_name] += 1
        self.target_damage[event.target] += event.damage
        
    def get_dps(self, duration_seconds: float) -> float:
        """Calculate damage per second"""
        if duration_seconds <= 0:
            return 0.0
        return self.total_damage / duration_seconds
    
    def get_crit_rate(self) -> float:
        """Calculate critical hit rate as percentage"""
        if self.total_hits == 0:
            return 0.0
        return (self.critical_hits / self.total_hits) * 100
    
    def get_average_damage(self) -> float:
        """Calculate average damage per hit"""
        if self.total_hits == 0:
            return 0.0
        return self.total_damage / self.total_hits


class CombatLogParser:
    """Parses combat log entries and tracks damage statistics"""
    
    # Regex patterns for different combat log formats
    PATTERNS = [
        # Pattern for: "Used [Skill] against [Target] and dealt [X] [Critical] damage."
        re.compile(
            r'Used\s+(?P<skill>.+?)\s+against\s+(?P<target>.+?)\s+and\s+dealt\s*'
            r'(?P<damage>[\d,]+)\s*(?P<critical>\[Critical\])?\s*damage\.',
            re.IGNORECASE
        ),
        # Pattern for: "Dealt additional damage of [X] to [Target]."
        re.compile(
            r'Dealt\s+additional\s+damage\s+of\s+(?P<damage>[\d,]+)\s+to\s+(?P<target>.+?)\.',
            re.IGNORECASE
        ),
    ]
    
    def __init__(self):
        self.stats = CombatStats()
        self.start_time: Optional[datetime] = None
        self.last_time: Optional[datetime] = None
        
    def parse_line(self, line: str, timestamp: Optional[datetime] = None) -> Optional[DamageEvent]:
        """Parse a single combat log line and extract damage information"""
        if timestamp is None:
            timestamp = datetime.now()
            
        # Try each pattern
        for pattern in self.PATTERNS:
            match = pattern.search(line)
            if match:
                groups = match.groupdict()
                
                # Extract damage (remove commas)
                damage_str = groups.get('damage', '0').replace(',', '')
                damage = int(damage_str)
                
                # Extract other fields
                skill = groups.get('skill', 'Additional Damage')
                target = groups.get('target', 'Unknown')
                is_critical = groups.get('critical') is not None
                
                event = DamageEvent(
                    timestamp=timestamp,
                    skill_name=skill,
                    target=target,
                    damage=damage,
                    is_critical=is_critical
                )
                
                # Update stats
                if self.start_time is None:
                    self.start_time = timestamp
                self.last_time = timestamp
                self.stats.add_event(event)
                
                return event
                
        return None
    
    def parse_lines(self, lines: List[str]) -> int:
        """Parse multiple combat log lines"""
        parsed_count = 0
        for line in lines:
            if self.parse_line(line):
                parsed_count += 1
        return parsed_count
    
    def get_combat_duration(self) -> float:
        """Get the duration of combat in seconds"""
        if self.start_time is None or self.last_time is None:
            return 0.0
        delta = self.last_time - self.start_time
        return max(delta.total_seconds(), 1.0)  # Minimum 1 second
    
    def get_current_dps(self) -> float:
        """Get current DPS based on combat duration"""
        duration = self.get_combat_duration()
        return self.stats.get_dps(duration)
    
    def reset(self):
        """Reset all statistics"""
        self.stats = CombatStats()
        self.start_time = None
        self.last_time = None
        
    def get_summary(self) -> Dict:
        """Get a summary of combat statistics"""
        duration = self.get_combat_duration()
        
        return {
            'total_damage': self.stats.total_damage,
            'total_hits': self.stats.total_hits,
            'critical_hits': self.stats.critical_hits,
            'crit_rate': self.stats.get_crit_rate(),
            'average_damage': self.stats.get_average_damage(),
            'dps': self.get_current_dps(),
            'duration': duration,
            'skill_breakdown': dict(self.stats.skill_damage),
            'target_breakdown': dict(self.stats.target_damage),
        }
