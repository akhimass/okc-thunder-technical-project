import {
  ChangeDetectorRef,
  Component,
  OnDestroy,
  OnInit,
  ViewEncapsulation
} from '@angular/core';
import {ActivatedRoute} from '@angular/router';
import {untilDestroyed, UntilDestroy} from '@ngneat/until-destroy';
import {PlayersService} from '../_services/players.service';
import { PlayerSummary } from './player-summary.interface';

@UntilDestroy()
@Component({
  selector: 'player-summary-component',
  templateUrl: './player-summary.component.html',
  styleUrls: ['./player-summary.component.scss'],
  encapsulation: ViewEncapsulation.None,
})
export class PlayerSummaryComponent implements OnInit, OnDestroy {

  playerSummary?: PlayerSummary;
  loading = false;
  error: string | null = null;

  constructor(
    protected activatedRoute: ActivatedRoute,
    protected cdr: ChangeDetectorRef,
    protected playersService: PlayersService,
  ) {}

  ngOnInit(): void {
    this.loading = true;
    this.playersService.getPlayerSummary(1).pipe(untilDestroyed(this)).subscribe({
      next: (data) => {
        this.playerSummary = data;
        this.loading = false;
        this.error = null;
        console.log('✅ Player Summary:', this.playerSummary);
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.error = 'Failed to load player summary';
        this.loading = false;
        console.error(err);
        this.cdr.detectChanges();
      },
    });
  }

  ngOnDestroy() {}
}