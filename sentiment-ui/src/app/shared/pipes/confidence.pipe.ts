import { Pipe, PipeTransform } from '@angular/core';

@Pipe({ name: 'confidence', standalone: true })
export class ConfidencePipe implements PipeTransform {
  public transform(value: number): string {
    return `${Math.round(value * 100)}%`;
  }
}
