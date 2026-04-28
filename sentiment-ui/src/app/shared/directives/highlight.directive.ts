import { Directive, ElementRef, Input, OnChanges, inject } from '@angular/core';

@Directive({
  selector: '[appHighlight]',
  standalone: true,
})
export class HighlightDirective implements OnChanges {
  private readonly el = inject(ElementRef<HTMLElement>);

  @Input() public appHighlight = '#fff59d';

  public ngOnChanges(): void {
    this.el.nativeElement.style.backgroundColor = this.appHighlight;
  }
}
