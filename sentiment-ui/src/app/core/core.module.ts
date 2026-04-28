import { NgModule, Optional, SkipSelf } from '@angular/core';

@NgModule()
export class CoreModule {
  public constructor(@Optional() @SkipSelf() parentModule: CoreModule | null) {
    if (parentModule) {
      throw new Error('CoreModule should only be imported once.');
    }
  }
}
