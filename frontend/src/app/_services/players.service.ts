import {HttpClient} from '@angular/common/http';
import {Injectable} from '@angular/core';
import {Observable, BehaviorSubject, throwError} from 'rxjs';
import {catchError, tap} from 'rxjs/operators';

import {BaseService} from './base.service';
import { PlayerSummary } from '../player-summary/player-summary.interface';

@Injectable({
  providedIn: 'root'
})
export class PlayersService extends BaseService {
  private playerSummarySubject = new BehaviorSubject<PlayerSummary | null>(null);
  playerSummary$ = this.playerSummarySubject.asObservable();

  constructor(protected http: HttpClient) {
    super(http);
  }

  getPlayerSummary(playerID: number): Observable<PlayerSummary> {
    const endpoint = `${this.baseUrl}/playerSummary/${playerID}`;
    return this.http.get<PlayerSummary>(endpoint).pipe(
      tap(summary => this.playerSummarySubject.next(summary)),
      catchError(err => {
        console.error('Error fetching player summary:', err);
        return throwError(() => new Error('Failed to fetch player summary'));
      })
    );
  }
}