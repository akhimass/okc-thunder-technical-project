// frontend/src/app/player-summary/player-summary.interface.ts

/**
 * Describes the shape of data returned from /api/v1/playerSummary/{playerID}.
 * Includes player metadata, total season stats, individual halfcourt actions,
 * and ranking comparisons.
 */

export interface PlayerSummary {
  player: {
    id: number;
    name: string;
    team: string | null;
    position?: string | null;
  };

  totals: {
    points: number;
    rebounds: number;
    assists: number;
    turnovers: number;
    avg_minutes: number;
    fg_percent: number;
    three_percent: number;
  };

  ranks?: {
    pointsRank?: number;
    reboundsRank?: number;
    assistsRank?: number;
    turnoversRank?: number;
  };

  actions?: HalfcourtAction[];
}

/**
 * Represents an individual halfcourt play — shot, pass, or turnover.
 */
export interface HalfcourtAction {
  type: 'Shot' | 'Pass' | 'Turnover';
  x: number;               // x-coordinate in feet (relative to basket center)
  y: number;               // y-coordinate in feet
  made?: boolean;          // true for made shots
  result?: string;         // optional: description (e.g., "missed 3PT")
  halfcourt_action:
    | 'Pick & Roll'
    | 'Isolation'
    | 'Post-up'
    | 'Off-Ball Screen';
}