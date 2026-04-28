import { Pipe, PipeTransform } from '@angular/core';

@Pipe({ name: 'sentimentColor', standalone: true })
export class SentimentColorPipe implements PipeTransform {
  public transform(sentiment: 'Positive' | 'Negative' | 'Neutral'): string {
    if (sentiment === 'Positive') return 'green';
    if (sentiment === 'Negative') return 'red';
    return 'gray';
  }
}
