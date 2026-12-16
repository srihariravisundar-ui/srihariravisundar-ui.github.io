import{$ as tt,$n as f,$r as ux,$t as Rc,A as Wt,An as _o,Ar as oe,At as Lc,Bn as be,C as Be,Cn as Xi,Cr as m0,D as Pe,Dn as _,Dt as K,F as yn$1,Fr as pr,Gn as cy,Gr as s_,Hn as br,Hr as qy,Ht as O,I as $n,In as b0,J as le$1,Jr as tn$1,Jt as Qe,K as Q,Kr as se,L as Gn,Ln as bS,Lr as pt,Lt as Mt,Nn as ae,Nr as pm,Or as np,Ot as Kv,Pn as an$1,Pr as pn$1,Pt as MI,Qn as en$1,Qr as up,Qt as R4,R as Ze,Rn as ba,Rt as My,Sn as Xe,Sr as le,Tr as my,Un as ce,Ut as O4,Vn as bf,Vr as qf,Wr as rt,Xn as de,Xr as uc,Y as z,Yn as dc,Yr as u$,Yt as Qf,Zn as ee,Zr as ue,_r as k,ai as x,bn as Ws,br as kt,ci as xr,cr as hS,ct as Bi,dt as Co,ei as vc,en as Re$1,er as fy,fi as ya,fr as ie,ft as Cr,gn as W,gr as ji,gt as Fn$1,hn as Vi,hr as je,ht as Fi,in as Sy,j as g$1,jn as _r,jr as ot,jt as Li,k as Vn,kn as _e,kt as LI,ln as Ty,mn as V_,mr as jI,mt as Ee,ni as vr,nn as Sp,nr as g0,oi as x4,or as gy,ot as At,pi as ye,pn as V,pr as j,pt as E0,q as Ut,qn as d0,qr as t4,qt as Pn$1,ri as we,rr as gT,si as xo,sn as Te,sr as h0,tn as Rn$1,tr as g,ui as y,un as U,vr as ke,w as Le,wr as mc,wt as J$1,xr as l0,z as ce$1}from"./main-KPG6V5QS.js";var Re=(()=>{class n{_elementRef=f(J$1);focus(){this._elementRef.nativeElement.focus()}static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[``,`cdkStepHeader`,``]],hostAttrs:[`role`,`tab`]})}return n})();var Fe=(()=>{class n{template=f(pt);static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[``,`cdkStepLabel`,``]]})}return n})();var J={NUMBER:`number`,EDIT:`edit`,DONE:`done`,ERROR:`error`};var ln=new g(`STEPPER_GLOBAL_OPTIONS`);var Se=(()=>{class n{_stepperOptions;_stepper=f(re);_displayDefaultIndicatorType;stepLabel;_childForms;content;stepControl;get interacted(){return this._interacted()}set interacted(e){this._interacted.set(e)}_interacted=ke(!1);interactedStream=new be;label;errorMessage;ariaLabel;ariaLabelledby;get state(){return this._state()}set state(e){this._state.set(e)}_state=ke(void 0);get editable(){return this._editable()}set editable(e){this._editable.set(e)}_editable=ke(!0);optional=!1;get completed(){let e=this._completedOverride(),t=this._interacted();return e??(t&&(!this.stepControl||pn(this.stepControl)))}set completed(e){this._completedOverride.set(e)}_completedOverride=ke(null);index=ke(-1);isSelected=V(()=>this._stepper.selectedIndex===this.index());indicatorType=V(()=>{let e=this.isSelected(),t=this.completed,r=this._state()??J.NUMBER,d=this._editable();return this._showError()&&this.hasError&&!e?J.ERROR:this._displayDefaultIndicatorType?!t||e?J.NUMBER:d?J.EDIT:J.DONE:t&&!e?J.DONE:t&&e?r:d&&e?J.EDIT:r});isNavigable=V(()=>{let e=this.isSelected();return this.completed||e||!this._stepper.linear});get hasError(){return this._customError()??this._getDefaultError()}set hasError(e){this._customError.set(e)}_customError=ke(null);_getDefaultError(){return this.interacted&&!!this.stepControl&&Yt(this.stepControl)}constructor(){let e=f(ln,{optional:!0});this._stepperOptions=e||{},this._displayDefaultIndicatorType=this._stepperOptions.displayDefaultIndicatorType!==!1}select(){this._stepper.selected=this}reset(){this._interacted.set(!1),this._completedOverride()!=null&&this._completedOverride.set(!1),this._customError()!=null&&this._customError.set(!1),this.stepControl&&(this._childForms?.forEach(e=>e.resetForm?.()),cn(this.stepControl))}ngOnChanges(){this._stepper._stateChanged()}_markAsInteracted(){this._interacted()||(this._interacted.set(!0),this.interactedStream.emit(this))}_showError(){return this._stepperOptions.showError??this._customError()!=null}static ɵfac=function(t){return new(t||n)};static ɵcmp=(function(){let e=[`*`];function t(r,d){r&1&&Qe(0)}return ee({type:n,selectors:[[`cdk-step`]],contentQueries:function(d,h,x){if(d&1&&my(x,Fe,5)(x,g$1,5),d&2){let P;Bi(P=Vi())&&(h.stepLabel=P.first),Bi(P=Vi())&&(h._childForms=P)}},viewQuery:function(d,h){if(d&1&&ji(pt,7),d&2){let x;Bi(x=Vi())&&(h.content=x.first)}},inputs:{stepControl:`stepControl`,label:`label`,errorMessage:`errorMessage`,ariaLabel:[0,`aria-label`,`ariaLabel`],ariaLabelledby:[0,`aria-labelledby`,`ariaLabelledby`],state:`state`,editable:[2,`editable`,`editable`,Re$1],optional:[2,`optional`,`optional`,Re$1],completed:[2,`completed`,`completed`,Re$1],hasError:[2,`hasError`,`hasError`,Re$1]},outputs:{interactedStream:`interacted`},exportAs:[`cdkStep`],features:[br],ngContentSelectors:e,decls:1,vars:0,template:function(d,h){d&1&&(tn$1(),cy(0,t,1,0,`ng-template`))},encapsulation:2})})()}return n})();var re=(()=>{class n{_dir=f(xo,{optional:!0});_changeDetectorRef=f(vc);_elementRef=f(J$1);_destroyed=new x;_keyManager;_steps;steps=new pr;_stepHeader;_sortedHeaders=new pr;get linear(){return this._linear()}set linear(e){this._linear.set(e)}_linear=ke(!1);get selectedIndex(){return this._selectedIndex()}set selectedIndex(e){this._steps?(this._isValidIndex(e),this.selectedIndex!==e&&(this.selected?._markAsInteracted(),!this._anyControlsInvalidOrPending(e)&&(e>=this.selectedIndex||this.steps.toArray()[e].editable)&&this._updateSelectedItemIndex(e))):this._selectedIndex.set(e)}_selectedIndex=ke(0);get selected(){return this.steps?this.steps.toArray()[this.selectedIndex]:void 0}set selected(e){this.selectedIndex=e&&this.steps?this.steps.toArray().indexOf(e):-1}selectionChange=new be;selectedIndexChange=new be;_groupId=f(xr).getId(`cdk-stepper-`);get orientation(){return this._orientation}set orientation(e){this._orientation=e,this._keyManager&&this._keyManager.withVerticalOrientation(e===`vertical`)}_orientation=`horizontal`;ngAfterContentInit(){this._steps.changes.pipe(Ws(this._steps),pn$1(this._destroyed)).subscribe(e=>{this.steps.reset(e.filter(t=>t._stepper===this)),this.steps.forEach((t,r)=>t.index.set(r)),this.steps.notifyOnChanges()})}ngAfterViewInit(){if(this._stepHeader.changes.pipe(Ws(this._stepHeader),pn$1(this._destroyed)).subscribe(e=>{this._sortedHeaders.reset(e.toArray().sort((t,r)=>t._elementRef.nativeElement.compareDocumentPosition(r._elementRef.nativeElement)&Node.DOCUMENT_POSITION_FOLLOWING?-1:1)),this._sortedHeaders.notifyOnChanges()}),this._keyManager=new np(this._sortedHeaders).withWrap().withHomeAndEnd().withVerticalOrientation(this._orientation===`vertical`),this._keyManager.updateActiveItem(this.selectedIndex),(this._dir?this._dir.change:je()).pipe(Ws(this._layoutDirection()),pn$1(this._destroyed)).subscribe(e=>this._keyManager?.withHorizontalOrientation(e)),this._keyManager.updateActiveItem(this.selectedIndex),this.steps.changes.subscribe(()=>{this.selected||this._selectedIndex.set(Math.max(this.selectedIndex-1,0))}),this._isValidIndex(this.selectedIndex)||this._selectedIndex.set(0),this.linear&&this.selectedIndex>0){let e=this.steps.toArray().slice(0,this._selectedIndex());for(let t of e)t._markAsInteracted()}}ngOnDestroy(){this._keyManager?.destroy(),this.steps.destroy(),this._sortedHeaders.destroy(),this._destroyed.next(),this._destroyed.complete()}next(){this.selectedIndex=Math.min(this._selectedIndex()+1,this.steps.length-1)}previous(){this.selectedIndex=Math.max(this._selectedIndex()-1,0)}reset(){this._updateSelectedItemIndex(0),this.steps.forEach(e=>e.reset()),this._stateChanged()}_getStepLabelId(e){return`${this._groupId}-label-${e}`}_getStepContentId(e){return`${this._groupId}-content-${e}`}_stateChanged(){this._changeDetectorRef.markForCheck()}_getAnimationDirection(e){let t=e-this._selectedIndex();return t<0?this._layoutDirection()===`rtl`?`next`:`previous`:t>0?this._layoutDirection()===`rtl`?`previous`:`next`:`current`}_getFocusIndex(){return this._keyManager?this._keyManager.activeItemIndex:this._selectedIndex()}_updateSelectedItemIndex(e){let t=this.steps.toArray(),r=this._selectedIndex();this.selectionChange.emit({selectedIndex:e,previouslySelectedIndex:r,selectedStep:t[e],previouslySelectedStep:t[r]}),this._keyManager&&(this._containsFocus()?this._keyManager.setActiveItem(e):this._keyManager.updateActiveItem(e)),this._selectedIndex.set(e),this.selectedIndexChange.emit(e),this._stateChanged()}_onKeydown(e){let t=Lc(e),r=e.keyCode,d=this._keyManager;d?.activeItemIndex!=null&&!t&&(r===32||r===13)?(this.selectedIndex=d.activeItemIndex,e.preventDefault()):d?.setFocusOrigin(`keyboard`).onKeydown(e)}_anyControlsInvalidOrPending(e){return this.linear&&e>=0?this.steps.toArray().slice(0,e).some(t=>{let r=t.stepControl;return(r?Yt(r)||dn(r)||!t.interacted:!t.completed)&&!t.optional&&!t._completedOverride()}):!1}_layoutDirection(){return this._dir&&this._dir.value===`rtl`?`rtl`:`ltr`}_containsFocus(){let e=this._elementRef.nativeElement,t=gT();return e===t||e.contains(t)}_isValidIndex(e){return e>-1&&(!this.steps||e<this.steps.length)}static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[``,`cdkStepper`,``]],contentQueries:function(t,r,d){if(t&1&&my(d,Se,5)(d,Re,5),t&2){let h;Bi(h=Vi())&&(r._steps=h),Bi(h=Vi())&&(r._stepHeader=h)}},inputs:{linear:[2,`linear`,`linear`,Re$1],selectedIndex:[2,`selectedIndex`,`selectedIndex`,qy],selected:`selected`,orientation:`orientation`},outputs:{selectionChange:`selectionChange`,selectedIndexChange:`selectedIndexChange`},exportAs:[`cdkStepper`]})}return n})();function Ce(n){return typeof n==`function`}function pn(n){return Ce(n)?n().valid():n.valid}function Yt(n){return Ce(n)?n().invalid():n.invalid}function dn(n){return Ce(n)?n().pending():n.pending}function cn(n){Ce(n)?n().reset():n.reset()}var Zt=(()=>{class n{_stepper=f(re);type=`submit`;static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[`button`,`cdkStepperNext`,``]],hostVars:1,hostBindings:function(t,r){t&1&&Li(`click`,function(){return r._stepper.next()}),t&2&&Fi(`type`,r.type)},inputs:{type:`type`}})}return n})();var Jt=(()=>{class n{_stepper=f(re);type=`button`;static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[`button`,`cdkStepperPrevious`,``]],hostVars:1,hostBindings:function(t,r){t&1&&Li(`click`,function(){return r._stepper.previous()}),t&2&&Fi(`type`,r.type)},inputs:{type:`type`}})}return n})();var Ae=(()=>{class n extends Fe{static ɵfac=(()=>{let e;return function(r){return(e||(e=_o(n)))(r||n)}})();static ɵdir=ae({type:n,selectors:[[``,`matStepLabel`,``]],features:[Xe]})}return n})();var mn=(()=>{class n{changes=new x;optionalLabel=`Optional`;completedLabel=`Completed`;editableLabel=`Editable`;static ɵfac=function(t){return new(t||n)};static ɵprov=k({token:n,factory:n.ɵfac})}return n})();var Ve=(()=>{class n extends Re{_intl=f(mn);_focusMonitor=f(Qf);_intlSubscription;state;label;errorMessage;iconOverrides;index;selected=!1;active=!1;optional=!1;disableRipple=!1;color;constructor(){super();let e=f(ot);e.load(Kv),e.load(Xi);let t=f(vc);this._intlSubscription=this._intl.changes.subscribe(()=>t.markForCheck())}ngAfterViewInit(){this._focusMonitor.monitor(this._elementRef,!0)}ngOnDestroy(){this._intlSubscription.unsubscribe(),this._focusMonitor.stopMonitoring(this._elementRef)}focus(e,t){e?this._focusMonitor.focusVia(this._elementRef,e,t):this._elementRef.nativeElement.focus(t)}_stringLabel(){return this.label instanceof Ae?null:this.label}_templateLabel(){return this.label instanceof Ae?this.label:null}_getHostElement(){return this._elementRef.nativeElement}_getDefaultTextForState(e){return e==`number`?`${this.index+1}`:e==`edit`?`create`:e==`error`?`warning`:e}_hasEmptyLabel(){return!this._stringLabel()&&!this._templateLabel()&&!this._hasOptionalLabel()&&!this._hasErrorLabel()}_hasOptionalLabel(){return this.optional&&this.state!==`error`}_hasErrorLabel(){return this.state===`error`}static ɵfac=function(t){return new(t||n)};static ɵcmp=(function(){let e=(g,M,c)=>({index:g,active:M,optional:c});function t(g,M){if(g&1&&fy(0,2),g&2){let c=_e();uc(`ngTemplateOutlet`,c.iconOverrides[c.state])(`ngTemplateOutletContext`,b0(2,e,c.index,c.active,c.optional))}}function r(g,M){if(g&1&&(ie(0,`span`,7),j(1),K()),g&2){let c=_e(2);_(),se(c._getDefaultTextForState(c.state))}}function d(g,M){if(g&1&&(ie(0,`span`,8),j(1),K()),g&2){let c=_e(3);_(),se(c._intl.completedLabel)}}function h(g,M){if(g&1&&(ie(0,`span`,8),j(1),K()),g&2){let c=_e(3);_(),se(c._intl.editableLabel)}}function x(g,M){if(g&1&&(ce(0,d,2,1,`span`,8)(1,h,2,1,`span`,8),ie(2,`mat-icon`,7),j(3),K()),g&2){let c=_e(2);le(c.state===`done`?0:c.state===`edit`?1:-1),_(3),se(c._getDefaultTextForState(c.state))}}function P(g,M){if(g&1&&ce(0,r,2,1,`span`,7)(1,x,4,2),g&2){let X=_e();le(X.state===`number`?0:1)}}function Q(g,M){g&1&&(ie(0,`div`,4),fy(1,9),K()),g&2&&(_(),uc(`ngTemplateOutlet`,M.template))}function Me(g,M){if(g&1&&(ie(0,`div`,4),j(1),K()),g&2){let c=_e();_(),se(c.label)}}function ke(g,M){if(g&1&&(ie(0,`div`,5),j(1),K()),g&2){let c=_e();_(),se(c._intl.optionalLabel)}}function we(g,M){if(g&1&&(ie(0,`div`,6),j(1),K()),g&2){let c=_e();_(),se(c.errorMessage)}}return ee({type:n,selectors:[[`mat-step-header`]],hostAttrs:[`role`,``,1,`mat-step-header`],hostVars:4,hostBindings:function(M,c){M&2&&(Rn$1(`mat-`+(c.color||`primary`)),de(`mat-step-header-empty-label`,c._hasEmptyLabel()))},inputs:{state:`state`,label:`label`,errorMessage:`errorMessage`,iconOverrides:`iconOverrides`,index:`index`,selected:`selected`,active:`active`,optional:`optional`,disableRipple:`disableRipple`,color:`color`},features:[Xe],decls:10,vars:17,consts:[[`matRipple`,``,1,`mat-step-header-ripple`,`mat-focus-indicator`,3,`matRippleTrigger`,`matRippleDisabled`],[1,`mat-step-icon-content`],[3,`ngTemplateOutlet`,`ngTemplateOutletContext`],[1,`mat-step-label`],[1,`mat-step-text-label`],[1,`mat-step-optional`],[1,`mat-step-sub-label-error`],[`aria-hidden`,`true`],[1,`cdk-visually-hidden`],[3,`ngTemplateOutlet`]],template:function(M,c){if(M&1&&(en$1(0,`div`,0),ie(1,`div`)(2,`div`,1),ce(3,t,1,6,`ng-container`,2)(4,P,2,1),K()(),ie(5,`div`,3),ce(6,Q,2,1,`div`,4)(7,Me,2,1,`div`,4),ce(8,ke,2,1,`div`,5),ce(9,we,2,1,`div`,6),K()),M&2){let X;uc(`matRippleTrigger`,c._getHostElement())(`matRippleDisabled`,c.disableRipple),_(),Rn$1(d0(`mat-step-icon-state-`,c.state,` mat-step-icon`)),de(`mat-step-icon-selected`,c.selected),_(2),le(c.iconOverrides&&c.iconOverrides[c.state]?3:4),_(2),de(`mat-step-label-active`,c.active)(`mat-step-label-selected`,c.selected)(`mat-step-label-error`,c.state==`error`),_(),le((X=c._templateLabel())?6:c._stringLabel()?7:-1,X),_(2),le(c._hasOptionalLabel()?8:-1),_(),le(c._hasErrorLabel()?9:-1)}},dependencies:[t4,ux,Rc],styles:[`.mat-step-header {
  overflow: hidden;
  outline: none;
  cursor: pointer;
  position: relative;
  box-sizing: content-box;
  -webkit-tap-highlight-color: transparent;
}
.mat-step-header:focus-visible .mat-focus-indicator::before {
  content: "";
}
.mat-step-header:hover[aria-disabled=true] {
  cursor: default;
}
.mat-step-header:hover:not([aria-disabled]), .mat-step-header:hover[aria-disabled=false] {
  background-color: var(--%NS%mat-stepper-header-hover-state-layer-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) calc(var(--%NS%mat-sys-hover-state-layer-opacity) * 100%), transparent));
  border-radius: var(--%NS%mat-stepper-header-hover-state-layer-shape, var(--%NS%mat-sys-corner-medium));
}
.mat-step-header:hover:not([aria-disabled]) .mat-step-header-ripple::before, .mat-step-header:hover[aria-disabled=false] .mat-step-header-ripple::before {
  border-radius: var(--%NS%mat-stepper-header-hover-state-layer-shape, var(--%NS%mat-sys-corner-medium));
}
.mat-step-header.cdk-keyboard-focused, .mat-step-header.cdk-program-focused {
  background-color: var(--%NS%mat-stepper-header-focus-state-layer-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) calc(var(--%NS%mat-sys-focus-state-layer-opacity) * 100%), transparent));
  border-radius: var(--%NS%mat-stepper-header-focus-state-layer-shape, var(--%NS%mat-sys-corner-medium));
}
.mat-step-header.cdk-keyboard-focused .mat-step-header-ripple::before, .mat-step-header.cdk-program-focused .mat-step-header-ripple::before {
  border-radius: var(--%NS%mat-stepper-header-focus-state-layer-shape, var(--%NS%mat-sys-corner-medium));
}
@media (hover: none) {
  .mat-step-header:hover {
    background: none;
  }
}
@media (forced-colors: active) {
  .mat-step-header {
    outline: solid 1px;
  }
  .mat-step-header[aria-selected=true] .mat-step-label {
    text-decoration: underline;
  }
  .mat-step-header[aria-disabled=true] {
    outline-color: GrayText;
  }
  .mat-step-header[aria-disabled=true] .mat-step-label,
  .mat-step-header[aria-disabled=true] .mat-step-icon,
  .mat-step-header[aria-disabled=true] .mat-step-optional {
    color: GrayText;
  }
}

.mat-step-optional {
  font-size: 12px;
  color: var(--%NS%mat-stepper-header-optional-label-text-color, var(--%NS%mat-sys-on-surface-variant));
}

.mat-step-sub-label-error {
  font-size: 12px;
  font-weight: normal;
}

.mat-step-icon {
  border-radius: var(--%NS%mat-stepper-header-icon-shape, var(--%NS%mat-sys-corner-full));
  height: 24px;
  width: 24px;
  flex-shrink: 0;
  position: relative;
  color: var(--%NS%mat-stepper-header-icon-foreground-color, var(--%NS%mat-sys-surface));
  background-color: var(--%NS%mat-stepper-header-icon-background-color, var(--%NS%mat-sys-on-surface-variant));
}

.mat-step-icon-content {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
}

.mat-step-icon .mat-icon {
  font-size: 16px;
  height: 16px;
  width: 16px;
}

.mat-step-icon-state-error {
  background-color: var(--%NS%mat-stepper-header-error-state-icon-background-color, transparent);
  color: var(--%NS%mat-stepper-header-error-state-icon-foreground-color, var(--%NS%mat-sys-error));
}
.mat-step-icon-state-error .mat-icon {
  font-size: 24px;
  height: 24px;
  width: 24px;
}

.mat-step-label {
  display: inline-block;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  min-width: 50px;
  vertical-align: middle;
  font-family: var(--%NS%mat-stepper-header-label-text-font, var(--%NS%mat-sys-title-small-font));
  font-size: var(--%NS%mat-stepper-header-label-text-size, var(--%NS%mat-sys-title-small-size));
  font-weight: var(--%NS%mat-stepper-header-label-text-weight, var(--%NS%mat-sys-title-small-weight));
  color: var(--%NS%mat-stepper-header-label-text-color, var(--%NS%mat-sys-on-surface-variant));
}
.mat-step-label.mat-step-label-active {
  color: var(--%NS%mat-stepper-header-selected-state-label-text-color, var(--%NS%mat-sys-on-surface-variant));
}
.mat-step-label.mat-step-label-error {
  color: var(--%NS%mat-stepper-header-error-state-label-text-color, var(--%NS%mat-sys-error));
  font-size: var(--%NS%mat-stepper-header-error-state-label-text-size, var(--%NS%mat-sys-title-small-size));
}
.mat-step-label.mat-step-label-selected {
  font-size: var(--%NS%mat-stepper-header-selected-state-label-text-size, var(--%NS%mat-sys-title-small-size));
  font-weight: var(--%NS%mat-stepper-header-selected-state-label-text-weight, var(--%NS%mat-sys-title-small-weight));
}
.mat-step-header-empty-label .mat-step-label {
  min-width: 0;
}

.mat-step-text-label {
  text-overflow: ellipsis;
  overflow: hidden;
}

.mat-step-header .mat-step-header-ripple {
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  position: absolute;
  pointer-events: none;
}

.mat-step-icon-selected {
  background-color: var(--%NS%mat-stepper-header-selected-state-icon-background-color, var(--%NS%mat-sys-primary));
  color: var(--%NS%mat-stepper-header-selected-state-icon-foreground-color, var(--%NS%mat-sys-on-primary));
}

.mat-step-icon-state-done {
  background-color: var(--%NS%mat-stepper-header-done-state-icon-background-color, var(--%NS%mat-sys-primary));
  color: var(--%NS%mat-stepper-header-done-state-icon-foreground-color, var(--%NS%mat-sys-on-primary));
}

.mat-step-icon-state-edit {
  background-color: var(--%NS%mat-stepper-header-edit-state-icon-background-color, var(--%NS%mat-sys-primary));
  color: var(--%NS%mat-stepper-header-edit-state-icon-foreground-color, var(--%NS%mat-sys-on-primary));
}
`],encapsulation:2})})()}return n})();var hn=(()=>{class n{templateRef=f(pt);name;static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[`ng-template`,`matStepperIcon`,``]],inputs:{name:[0,`matStepperIcon`,`name`]}})}return n})();var un=(()=>{class n{_template=f(pt);static ɵfac=function(t){return new(t||n)};static ɵdir=ae({type:n,selectors:[[`ng-template`,`matStepContent`,``]]})}return n})();var He=(()=>{class n extends Se{_errorStateMatcher=f($n,{skipSelf:!0});_viewContainerRef=f(At);_isSelected=W.EMPTY;stepLabel=void 0;color;_lazyContent;_portal;ngAfterContentInit(){this._isSelected=this._stepper.steps.changes.pipe(pm(()=>this._stepper.selectionChange.pipe(oe(e=>e.selectedStep===this),Ws(this._stepper.selected===this)))).subscribe(e=>{e&&this._lazyContent&&!this._portal&&(this._portal=new Pn$1(this._lazyContent._template,this._viewContainerRef))})}ngOnDestroy(){this._isSelected.unsubscribe()}isErrorState(e,t){let r=this._errorStateMatcher.isErrorState(e,t),d=!!(e&&e.invalid&&this.interacted);return r||d}isSignalErrorState(e){let t=this._errorStateMatcher.isSignalErrorState?.(e)??!1,r=!!(e&&e().invalid()&&this.interacted);return t||r}static ɵfac=(()=>{let e;return function(r){return(e||(e=_o(n)))(r||n)}})();static ɵcmp=(function(){let e=[`*`];function t(d,h){}function r(d,h){if(d&1&&(Qe(0),dc(1,t,0,0,`ng-template`,0)),d&2){let x=_e();_(),uc(`cdkPortalOutlet`,x._portal)}}return ee({type:n,selectors:[[`mat-step`]],contentQueries:function(h,x,P){if(h&1&&my(P,Ae,5)(P,un,5),h&2){let Q;Bi(Q=Vi())&&(x.stepLabel=Q.first),Bi(Q=Vi())&&(x._lazyContent=Q.first)}},hostAttrs:[`hidden`,``],inputs:{color:`color`},exportAs:[`matStep`],features:[mc([{provide:$n,useExisting:n},{provide:Se,useExisting:n}]),Xe],ngContentSelectors:e,decls:1,vars:0,consts:[[3,`cdkPortalOutlet`]],template:function(h,x){h&1&&(tn$1(),dc(0,r,2,1,`ng-template`))},dependencies:[Sp],encapsulation:2})})()}return n})();var $e=(()=>{class n extends re{_ngZone=f(O);_renderer=f(Mt);_animationsDisabled=an$1();_cleanupTransition;_isAnimating=ke(!1);_stepHeader=void 0;_animatedContainers;_steps=void 0;steps=new pr;_icons;animationDone=new be;disableRipple=!1;color;labelPosition=`end`;headerPosition=`top`;ariaLabel=null;headerPrefix=Ee(null);_iconOverrides={};get animationDuration(){return this._animationDuration}set animationDuration(e){/^[0-9]+(?:\.[0-9]+)?$/.test(e)?this._animationDuration=e+`ms`:/^[0-9]+(?:\.[0-9]+)?(?:ms|s)$/.test(e)?this._animationDuration=e:this._animationDuration=``}_animationDuration=``;_isServer=!f(ue).isBrowser;constructor(){super();let t=f(J$1).nativeElement.nodeName.toLowerCase();this.orientation=t===`mat-vertical-stepper`?`vertical`:`horizontal`}ngAfterContentInit(){super.ngAfterContentInit(),this._icons.forEach(({name:e,templateRef:t})=>this._iconOverrides[e]=t),this.steps.changes.pipe(pn$1(this._destroyed)).subscribe(()=>this._stateChanged()),this.selectedIndexChange.pipe(pn$1(this._destroyed)).subscribe(()=>{let e=this._getAnimationDuration();e===`0ms`||e===`0s`?this._onAnimationDone():this._isAnimating.set(!0)}),this._ngZone.runOutsideAngular(()=>{this._animationsDisabled||setTimeout(()=>{this._elementRef.nativeElement.classList.add(`mat-stepper-animations-enabled`),this._cleanupTransition=this._renderer.listen(this._elementRef.nativeElement,`transitionend`,this._handleTransitionend)},200)})}ngAfterViewInit(){if(super.ngAfterViewInit(),typeof queueMicrotask==`function`){let e=!1;this._animatedContainers.changes.pipe(Ws(null),pn$1(this._destroyed)).subscribe(()=>queueMicrotask(()=>{e||(e=!0,this.animationDone.emit()),this._stateChanged()}))}}ngOnDestroy(){super.ngOnDestroy(),this._cleanupTransition?.()}_getAnimationDuration(){return this._animationsDisabled?`0ms`:this.animationDuration?this.animationDuration:this.orientation===`horizontal`?`500ms`:`225ms`}_handleTransitionend=e=>{let t=e.target;if(!t)return;let r=this.orientation===`horizontal`&&e.propertyName===`transform`&&t.classList.contains(`mat-horizontal-stepper-content-current`),d=this.orientation===`vertical`&&e.propertyName===`grid-template-rows`&&t.classList.contains(`mat-vertical-content-container-active`);(r||d)&&this._animatedContainers.find(x=>x.nativeElement===t)&&this._onAnimationDone()};_onAnimationDone(){this._isAnimating.set(!1),this.animationDone.emit()}static ɵfac=function(t){return new(t||n)};static ɵcmp=(function(){let e=[`animatedContainer`],t=[`*`],r=u=>({steps:u}),d=u=>({step:u});function h(u,v){u&1&&Qe(0)}function x(u,v){if(u&1&&(ie(0,`div`,5),fy(1,9)(2,6),K()),u&2){let p=_e(2),m=jI(6);_(),uc(`ngTemplateOutlet`,p.headerPrefix()),_(),uc(`ngTemplateOutlet`,m)(`ngTemplateOutletContext`,h0(3,r,p.steps))}}function P(u,v){if(u&1&&fy(0,6),u&2){let p=_e(2),m=jI(6);uc(`ngTemplateOutlet`,m)(`ngTemplateOutletContext`,h0(2,r,p.steps))}}function Q(u,v){if(u&1&&(ie(0,`div`,10,2),fy(2,9),K()),u&2){let p=v.$implicit,m=v.$index,k=_e(2);Rn$1(`mat-horizontal-stepper-content-`+k._getAnimationDirection(m)),uc(`id`,k._getStepContentId(m)),ye(`aria-labelledby`,k._getStepLabelId(m))(`inert`,k.selectedIndex===m?null:``),_(2),uc(`ngTemplateOutlet`,p.content)}}function Me(u,v){if(u&1&&(ie(0,`div`,3),ce(1,x,3,5,`div`,5)(2,P,1,4,`ng-container`,6),ie(3,`div`,7),vr(4,Q,3,6,`div`,8,MI),K()()),u&2){let p=_e();_(),le(p.headerPrefix()?1:2),_(3),_r(p.steps)}}function ke(u,v){if(u&1&&fy(0,9),u&2){let p=_e(2);uc(`ngTemplateOutlet`,p.headerPrefix())}}function we(u,v){if(u&1&&(ie(0,`div`,11),fy(1,6),ie(2,`div`,12,2)(4,`div`,13)(5,`div`,14),fy(6,9),K()()()()),u&2){let p=v.$implicit,m=v.$index,k=v.$index,oe=v.$count,se=_e(2),on=jI(4);_(),uc(`ngTemplateOutlet`,on)(`ngTemplateOutletContext`,h0(11,d,p)),_(),de(`mat-stepper-vertical-line`,k!==oe-1)(`mat-vertical-content-container-active`,se.selectedIndex===m),ye(`inert`,se.selectedIndex===m?null:``)(`aria-label`,se.ariaLabel),_(2),uc(`id`,se._getStepContentId(m)),ye(`aria-labelledby`,se._getStepLabelId(m)),_(2),uc(`ngTemplateOutlet`,p.content)}}function g(u,v){if(u&1&&(ie(0,`div`,4),ce(1,ke,1,1,`ng-container`,9),vr(2,we,7,13,`div`,11,MI),K()),u&2){let p=_e();_(),le(p.headerPrefix()?1:-1),_(),_r(p.steps)}}function M(u,v){if(u&1){let p=bf();ie(0,`mat-step-header`,15),Li(`click`,function(){let k=ba(p).step;return ya(k.select())})(`keydown`,function(k){ba(p);let oe=_e();return ya(oe._onKeydown(k))}),K()}if(u&2){let p=v.step,m=_e();de(`mat-horizontal-stepper-header`,m.orientation===`horizontal`)(`mat-vertical-stepper-header`,m.orientation===`vertical`),uc(`tabIndex`,m._getFocusIndex()===p.index()?0:-1)(`id`,m._getStepLabelId(p.index()))(`index`,p.index())(`state`,p.indicatorType())(`label`,p.stepLabel||p.label)(`selected`,p.isSelected())(`active`,p.isNavigable())(`optional`,p.optional)(`errorMessage`,p.errorMessage)(`iconOverrides`,m._iconOverrides)(`disableRipple`,m.disableRipple||!p.isNavigable())(`color`,p.color||m.color),ye(`role`,m.orientation===`horizontal`?`tab`:`button`)(`aria-posinset`,m.orientation===`horizontal`?p.index()+1:null)(`aria-setsize`,m.orientation===`horizontal`?m.steps.length:null)(`aria-selected`,m.orientation===`horizontal`?p.isSelected():null)(`aria-current`,m.orientation===`vertical`&&p.isSelected()?`step`:null)(`aria-expanded`,m.orientation===`vertical`?p.isSelected():null)(`aria-controls`,m._getStepContentId(p.index()))(`aria-label`,p.ariaLabel||null)(`aria-labelledby`,!p.ariaLabel&&p.ariaLabelledby?p.ariaLabelledby:null)(`aria-disabled`,p.isNavigable()?null:!0)}}function c(u,v){u&1&&en$1(0,`div`,17)}function X(u,v){if(u&1&&(fy(0,6),ce(1,c,1,0,`div`,17)),u&2){let p=v.$implicit,m=v.$index,k=v.$count;_e(2);let oe=jI(4);uc(`ngTemplateOutlet`,oe)(`ngTemplateOutletContext`,h0(3,d,p)),_(),le(m!==k-1?1:-1)}}function rn(u,v){if(u&1&&(ie(0,`div`,16),vr(1,X,2,5,null,null,MI),K()),u&2){let p=v.steps,m=_e();ye(`aria-label`,m.ariaLabel),_(),_r(p)}}return ee({type:n,selectors:[[`mat-stepper`],[`mat-vertical-stepper`],[`mat-horizontal-stepper`],[``,`matStepper`,``]],contentQueries:function(v,p,m){if(v&1&&my(m,He,5)(m,hn,5),v&2){let k;Bi(k=Vi())&&(p._steps=k),Bi(k=Vi())&&(p._icons=k)}},viewQuery:function(v,p){if(v&1&&ji(Ve,5)(e,5),v&2){let m;Bi(m=Vi())&&(p._stepHeader=m),Bi(m=Vi())&&(p._animatedContainers=m)}},hostVars:14,hostBindings:function(v,p){v&2&&(Co(`--%NS%mat-stepper-animation-duration`,p._getAnimationDuration()),de(`mat-stepper-horizontal`,p.orientation===`horizontal`)(`mat-stepper-vertical`,p.orientation===`vertical`)(`mat-stepper-label-position-end`,p.orientation===`horizontal`&&p.labelPosition==`end`)(`mat-stepper-label-position-bottom`,p.orientation===`horizontal`&&p.labelPosition==`bottom`)(`mat-stepper-header-position-bottom`,p.headerPosition===`bottom`)(`mat-stepper-animating`,p._isAnimating()))},inputs:{disableRipple:`disableRipple`,color:`color`,labelPosition:`labelPosition`,headerPosition:`headerPosition`,ariaLabel:[0,`aria-label`,`ariaLabel`],headerPrefix:[1,`headerPrefix`],animationDuration:`animationDuration`},outputs:{animationDone:`animationDone`},exportAs:[`matStepper`,`matVerticalStepper`,`matHorizontalStepper`],features:[mc([{provide:re,useExisting:n}]),Xe],ngContentSelectors:t,decls:7,vars:2,consts:[[`stepTemplate`,``],[`horizontalStepsTemplate`,``],[`animatedContainer`,``],[1,`mat-horizontal-stepper-wrapper`],[1,`mat-vertical-stepper-wrapper`],[1,`mat-horizontal-stepper-header-wrapper`],[3,`ngTemplateOutlet`,`ngTemplateOutletContext`],[1,`mat-horizontal-content-container`],[`role`,`tabpanel`,1,`mat-horizontal-stepper-content`,3,`id`,`class`],[3,`ngTemplateOutlet`],[`role`,`tabpanel`,1,`mat-horizontal-stepper-content`,3,`id`],[1,`mat-step`],[1,`mat-vertical-content-container`],[`role`,`region`,1,`mat-vertical-stepper-content`,3,`id`],[1,`mat-vertical-content`],[3,`click`,`keydown`,`tabIndex`,`id`,`index`,`state`,`label`,`selected`,`active`,`optional`,`errorMessage`,`iconOverrides`,`disableRipple`,`color`],[`aria-orientation`,`horizontal`,`role`,`tablist`,1,`mat-horizontal-stepper-header-container`],[1,`mat-stepper-horizontal-line`]],template:function(v,p){if(v&1&&(tn$1(),ce(0,h,1,0),ce(1,Me,6,1,`div`,3)(2,g,4,1,`div`,4),dc(3,M,1,26,`ng-template`,null,0,E0)(5,rn,3,1,`ng-template`,null,1,E0)),v&2){let m;le(p._isServer?0:-1),_(),le((m=p.orientation)===`horizontal`?1:m===`vertical`?2:-1)}},dependencies:[ux,Ve],styles:[`.mat-stepper-vertical,
.mat-stepper-horizontal {
  display: block;
  font-family: var(--%NS%mat-stepper-container-text-font, var(--%NS%mat-sys-body-medium-font));
  background: var(--%NS%mat-stepper-container-color, var(--%NS%mat-sys-surface));
}

.mat-horizontal-stepper-header-wrapper {
  align-items: center;
  display: flex;
}

.mat-horizontal-stepper-header-container {
  white-space: nowrap;
  display: flex;
  align-items: center;
  flex-grow: 1;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header-container {
  align-items: flex-start;
}
.mat-stepper-header-position-bottom .mat-horizontal-stepper-header-container {
  order: 1;
}

.mat-stepper-horizontal-line {
  border-top-width: 1px;
  border-top-style: solid;
  flex: auto;
  height: 0;
  margin: 0 -16px;
  min-width: 32px;
  border-top-color: var(--%NS%mat-stepper-line-color, var(--%NS%mat-sys-outline));
}
.mat-stepper-label-position-bottom .mat-stepper-horizontal-line {
  margin: 0;
  min-width: 0;
  position: relative;
  top: calc(calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2) + 12px);
}

.mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:first-child)::before, [dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:last-child)::before, .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:last-child)::after, [dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:first-child)::after {
  border-top-width: 1px;
  border-top-style: solid;
  content: "";
  display: inline-block;
  height: 0;
  position: absolute;
  width: calc(50% - 20px);
}

.mat-horizontal-stepper-header {
  display: flex;
  overflow: hidden;
  align-items: center;
  padding: 0 24px;
  height: var(--%NS%mat-stepper-header-height, 72px);
}
.mat-horizontal-stepper-header .mat-step-icon {
  margin-right: 8px;
  flex: none;
}
[dir=rtl] .mat-horizontal-stepper-header .mat-step-icon {
  margin-right: 0;
  margin-left: 8px;
}
.mat-horizontal-stepper-header.mat-step-header-empty-label .mat-step-icon {
  margin: 0;
}
.mat-horizontal-stepper-header::before, .mat-horizontal-stepper-header::after {
  border-top-color: var(--%NS%mat-stepper-line-color, var(--%NS%mat-sys-outline));
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header {
  padding: calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2) 24px;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header::before, .mat-stepper-label-position-bottom .mat-horizontal-stepper-header::after {
  top: calc(calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2) + 12px);
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header {
  box-sizing: border-box;
  flex-direction: column;
  height: auto;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:last-child)::after, [dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:first-child)::after {
  right: 0;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:first-child)::before, [dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:not(:last-child)::before {
  left: 0;
}
[dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:last-child::before, [dir=rtl] .mat-stepper-label-position-bottom .mat-horizontal-stepper-header:first-child::after {
  display: none;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header .mat-step-icon {
  margin-right: 0;
  margin-left: 0;
}
.mat-stepper-label-position-bottom .mat-horizontal-stepper-header .mat-step-label {
  padding: 16px 0 0 0;
  text-align: center;
  width: 100%;
}

.mat-vertical-stepper-header {
  display: flex;
  align-items: center;
  height: 24px;
  padding: calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2) 24px;
}
.mat-vertical-stepper-header .mat-step-icon {
  margin-right: 12px;
}
[dir=rtl] .mat-vertical-stepper-header .mat-step-icon {
  margin-right: 0;
  margin-left: 12px;
}

.mat-horizontal-stepper-wrapper {
  display: flex;
  flex-direction: column;
}

.mat-horizontal-stepper-content {
  visibility: hidden;
  overflow: hidden;
  outline: 0;
  height: 0;
}
.mat-stepper-animations-enabled .mat-horizontal-stepper-content {
  transition: transform var(--%NS%mat-stepper-animation-duration, 0) cubic-bezier(0.35, 0, 0.25, 1);
}
.mat-horizontal-stepper-content.mat-horizontal-stepper-content-previous {
  transform: translate3d(-100%, 0, 0);
}
.mat-horizontal-stepper-content.mat-horizontal-stepper-content-next {
  transform: translate3d(100%, 0, 0);
}
.mat-horizontal-stepper-content.mat-horizontal-stepper-content-current {
  visibility: visible;
  transform: none;
  height: auto;
}
.mat-stepper-horizontal:not(.mat-stepper-animating) .mat-horizontal-stepper-content.mat-horizontal-stepper-content-current {
  overflow: visible;
}

.mat-horizontal-content-container {
  overflow: hidden;
  padding: 0 24px 24px 24px;
}
@media (forced-colors: active) {
  .mat-horizontal-content-container {
    outline: solid 1px;
  }
}
.mat-stepper-header-position-bottom .mat-horizontal-content-container {
  padding: 24px 24px 0 24px;
}

.mat-vertical-content-container {
  display: grid;
  grid-template-rows: 0fr;
  grid-template-columns: 100%;
  margin-left: 36px;
  border: 0;
  position: relative;
}
.mat-stepper-animations-enabled .mat-vertical-content-container {
  transition: grid-template-rows var(--%NS%mat-stepper-animation-duration, 0) cubic-bezier(0.4, 0, 0.2, 1);
}
.mat-vertical-content-container.mat-vertical-content-container-active {
  grid-template-rows: 1fr;
}
.mat-step:last-child .mat-vertical-content-container {
  border: none;
}
@media (forced-colors: active) {
  .mat-vertical-content-container {
    outline: solid 1px;
  }
}
[dir=rtl] .mat-vertical-content-container {
  margin-left: 0;
  margin-right: 36px;
}
@supports not (grid-template-rows: 0fr) {
  .mat-vertical-content-container {
    height: 0;
  }
  .mat-vertical-content-container.mat-vertical-content-container-active {
    height: auto;
  }
}

.mat-stepper-vertical-line::before {
  content: "";
  position: absolute;
  left: 0;
  border-left-width: 1px;
  border-left-style: solid;
  border-left-color: var(--%NS%mat-stepper-line-color, var(--%NS%mat-sys-outline));
  top: calc(8px - calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2));
  bottom: calc(8px - calc((var(--%NS%mat-stepper-header-height, 72px) - 24px) / 2));
}
[dir=rtl] .mat-stepper-vertical-line::before {
  left: auto;
  right: 0;
}

.mat-vertical-stepper-content {
  overflow: hidden;
  outline: 0;
  visibility: hidden;
}
.mat-stepper-animations-enabled .mat-vertical-stepper-content {
  transition: visibility var(--%NS%mat-stepper-animation-duration, 0) linear;
}
.mat-vertical-content-container-active > .mat-vertical-stepper-content {
  visibility: visible;
}

.mat-vertical-content {
  padding: 0 24px 24px 24px;
}
`],encapsulation:2})})()}return n})();var Xt=(()=>{class n extends Zt{static ɵfac=(()=>{let e;return function(r){return(e||(e=_o(n)))(r||n)}})();static ɵdir=ae({type:n,selectors:[[`button`,`matStepperNext`,``]],hostAttrs:[1,`mat-stepper-next`],hostVars:1,hostBindings:function(t,r){t&2&&Fi(`type`,r.type)},features:[Xe]})}return n})();var en=(()=>{class n extends Jt{static ɵfac=(()=>{let e;return function(r){return(e||(e=_o(n)))(r||n)}})();static ɵdir=ae({type:n,selectors:[[`button`,`matStepperPrevious`,``]],hostAttrs:[1,`mat-stepper-previous`],hostVars:1,hostBindings:function(t,r){t&2&&Fi(`type`,r.type)},features:[Xe]})}return n})();var tn=(()=>{class n{static ɵfac=function(t){return new(t||n)};static ɵmod=Te({type:n});static ɵinj=we({providers:[$n],imports:[$e,Ve,Cr]})}return n})();var gn=[`st`];var vn=(n,o)=>({f:n,v:o});var bn=()=>({});var nn=(n,o)=>o.k;var _n=(n,o)=>o[0];function yn(n,o){if(n&1){let e=bf();ie(0,`button`,53),Li(`click`,function(){let r=ba(e).$implicit,d=_e(),h=jI(18);return d.setPart(r.k),ya(d.adv(h))}),ie(1,`span`,54)(2,`mat-icon`),j(3),K()(),ie(4,`b`),j(5),K(),ie(6,`span`,23),j(7),K()()}if(n&2){let e=o.$implicit,t=_e();de(`on`,t.d().anchor.f===e.k),ye(`aria-pressed`,t.d().anchor.f===e.k),_(3),se(e.i),_(2),se(e.n),_(2),rt(``,e.v.length,` options`)}}function xn(n,o){if(n&1){let e=bf();ie(0,`button`,55),Li(`click`,function(){let r=ba(e).$implicit,d=_e(),h=jI(18);return d.setValue(r),ya(d.adv(h))}),K()}if(n&2){let e=o.$implicit,t=_e();uc(`k`,t.part().k)(`v`,e)(`state`,t.d().anchor.v===e?`on`:``)(`tip`,t.count(e)?t.count(e)+(t.count(e)===1?` rule already starts`:` rules already start`)+` here`:``)}}function Sn(n,o){n&1&&(ie(0,`mat-icon`,58),j(1,`check_circle`),K())}function Cn(n,o){if(n&1){let e=bf();ie(0,`button`,53),Li(`click`,function(){let r=ba(e).$implicit,d=_e();return ya(d.toggleLim(r.k))}),ie(1,`span`,56)(2,`span`,57)(3,`mat-icon`),j(4),K()(),ie(5,`b`),j(6),K(),en$1(7,`span`,6),ce(8,Sn,2,0,`mat-icon`,58),K(),ie(9,`span`,23),j(10),K()()}if(n&2){let e=o.$implicit,t=_e();de(`on`,t.lim().includes(e.k)),ye(`aria-pressed`,t.lim().includes(e.k)),_(4),se(e.i),_(2),se(e.n),_(2),le(t.lim().includes(e.k)?8:-1),_(2),se(e.v.join(`, `))}}function Mn(n,o){if(n&1){let e=bf();ie(0,`button`,63),Li(`click`,function(){let r=ba(e).$implicit,d=_e().$implicit,h=_e();return ya(h.toggle(d,r))}),K()}if(n&2){let e=o.$implicit,t=_e().$implicit,r=_e();uc(`k`,t)(`v`,e)(`state`,r.state(t,e))(`tip`,r.tip(t,e))}}function kn(n,o){if(n&1&&(ie(0,`div`,26)(1,`div`,59)(2,`span`,60)(3,`mat-icon`),j(4),K()(),ie(5,`b`),j(6),K(),ie(7,`span`,61),j(8),K()(),ie(9,`div`,17),vr(10,Mn,1,4,`button`,62,MI),K()()),n&2){let e=o.$implicit,t=_e();_(2),ye(`data-p`,t.store.pi(e)),_(2),se(t.store.attr(e).i),_(2),se(t.store.attr(e).n),_(),de(`on`,!!t.d().allows[e]?.length),_(),se(t.allowedText(e)),_(2),_r(t.store.attr(e).v)}}function wn(n,o){n&1&&(ie(0,`span`,23),j(1,`Select what works, and leave out at least one option`),K())}function In(n,o){if(n&1&&(ie(0,`b`),j(1),K()),n&2){let e=_e();_(),Sy(``,e.part().n,` `,e.d().anchor.v)}}function En(n,o){if(n&1&&(ie(0,`b`),j(1),K(),ie(2,`span`,43),j(3,`…`),K()),n&2){let e=_e();_(),se(e.part().n)}}function Nn(n,o){n&1&&(ie(0,`span`,43),j(1,`Not chosen yet`),K())}function zn(n,o){if(n&1&&(ie(0,`div`)(1,`b`),j(2),K(),j(3),K()),n&2){let e=o.$implicit,t=_e();_(2),se(t.store.attr(e[0]).n),_(),rt(` `,e[1].join(`, `))}}function Tn(n,o){if(n&1&&(ie(0,`span`,43),j(1),K()),n&2){let e=_e();_(),se(e.lim().length?e.lims()+`: choose in step 4`:`Not chosen yet`)}}function Dn(n,o){if(n&1&&(ie(0,`span`,49),j(1),K()),n&2){let e=_e();_(),rt(`−`,e.before()-e.after())}}function On(n,o){if(n&1&&(ie(0,`div`,50)(1,`mat-icon`),j(2,`error`),K(),ie(3,`div`,64)(4,`b`),j(5,`Clash.`),K(),j(6),K()()),n&2){let e=_e();_(6),rt(` Makes `,e.issueText(),` impossible to build.`)}}function Pn(n,o){if(n&1&&(ie(0,`a`,65),j(1),K(),j(2,` already does this. `)),n&2){let e=o;uc(`routerLink`,`/rules/`+e.id),_(),se(e.name)}}function Ln(n,o){n&1&&j(0,` Live rules already cover it. `)}function Rn(n,o){if(n&1&&(ie(0,`div`,51)(1,`mat-icon`),j(2,`info`),K(),ie(3,`div`,64),j(4,`This changes nothing.`),ce(5,Pn,3,2)(6,Ln,1,0),K()()),n&2){let e,t=_e();_(5),le((e=t.same())?5:6,e)}}function Fn(n,o){n&1&&(ie(0,`div`,52)(1,`mat-icon`),j(2,`check_circle`),K(),ie(3,`div`,64),j(4,`Every option can still be built.`),K()())}var an=class n{adv(o){setTimeout(()=>o.next())}store=f(Fn$1);router=f(le$1);route=f(Q);dialog=f(tt);d=ke(this.store.newRule());lim=ke([]);note=``;constructor(){let o=this.route.snapshot.queryParamMap,e=o.get(`f`),t=o.get(`v`);e&&this.d.update(r=>U(y({},r),{anchor:{f:e,v:t??``}})),e&&this.store.A().some(r=>r.k===e)&&kt(()=>{let r=this.stp();r&&(r.next(),t&&setTimeout(()=>r.next()))})}stp=u$(`st`);part=V(()=>this.store.attr(this.d().anchor.f));others=V(()=>this.store.A().filter(o=>o.k!==this.d().anchor.f));count=o=>this.store.rules().filter(e=>e.anchor.f===this.d().anchor.f&&e.anchor.v===o&&e.status!==`retired`).length;base=V(()=>this.store.live());before=V(()=>R4(this.store.all(),this.base()));after=V(()=>R4(this.store.all(),this.base().concat([this.d()])));issues=V(()=>this.d().anchor.v?s_(this.d(),this.store.A(),this.store.all(),this.base()):[]);knock=V(()=>O4(this.d(),this.store.A(),this.store.all(),this.base()).filter(o=>this.lim().includes(o.k)));patch(o){this.d.update(e=>y(y({},e),o))}setPart(o){o!==this.d().anchor.f&&(this.d.update(e=>U(y({},e),{anchor:{f:o,v:``},allows:{}})),this.lim.set([]))}setValue(o){this.d.update(e=>U(y({},e),{anchor:U(y({},e.anchor),{v:o}),name:``}))}toggleLim(o){let e=this.lim();this.lim.set(e.includes(o)?e.filter(t=>t!==o):[...e,o]),e.includes(o)&&this.d.update(t=>{let r=y({},t.allows);return delete r[o],U(y({},t),{allows:r})})}cur(o){let e=this.d().allows[o];return e?.length?e:this.store.attr(o).v}knockAll=V(()=>O4(this.d(),this.store.A(),this.store.all(),this.base()));state(o,e){let t=this.d().allows[o];return t?.length&&!t.includes(e)?`off`:this.knockAll().some(r=>r.k===o&&r.v===e)?`blocked`:t?.length?`on`:``}tip(o,e){let t=this.knockAll().find(r=>r.k===o&&r.v===e);return t?.by[0]?`Already blocked by `+t.by[0].name:``}allowedText(o){let e=this.store.attr(o).v.length,t=this.d().allows[o]?.length??0;return t?t>=e?`All work, so no limit here`:`${t} of ${e} work`:`Nothing selected yet`}same=V(()=>this.store.live().find(o=>o.anchor.f===this.d().anchor.f&&o.anchor.v===this.d().anchor.v));lims=V(()=>this.lim().map(o=>this.store.attr(o).n).join(`, `));issueText=V(()=>this.issues().slice(0,3).map(o=>o.v).join(`, `));toggle(o,e){let t=this.store.attr(o).v,r=this.d().allows[o]??[],d=r.includes(e)?r.filter(h=>h!==e):t.filter(h=>r.includes(h)||h===e);this.d.update(h=>{let x=y({},h.allows);return d.length?x[o]=d:delete x[o],U(y({},h),{allows:x})})}done=!1;canLeave(){return this.done||!this.d().anchor.v?!0:this.dialog.open(z,{data:{title:`Leave this guided rule?`,body:`You have not saved it yet.`,ok:`Discard`,alt:this.store.limited(this.d()).length?`Save draft`:void 0,cancel:`Keep going`,warn:!0}}).afterClosed().pipe(oe(o=>o===`alt`?(this.done=!0,this.store.saveRule(U(y({},this.d()),{name:this.d().name||this.store.suggestName(this.d())}),`draft`,this.note.trim()),this.store.toast(`Draft saved`),!0):o===!0))}finish(o){this.done=!0;let e=this.store.saveRule(U(y({},this.d()),{name:this.d().name||this.store.suggestName(this.d())}),o,this.note.trim());o===`review`?this.router.navigateByUrl(`/sent/`+e.id):(this.router.navigateByUrl(`/rules/`+e.id),this.store.toast(`Draft saved`))}static ɵfac=function(e){return new(e||n)};static ɵcmp=ee({type:n,selectors:[[`ng-component`]],viewQuery:function(e,t){e&1&&gy(t.stp,gn,5),e&2&&LI()},decls:131,vars:26,consts:[[`st`,``],[1,`page`],[1,`ph`],[1,`hic`],[1,`title`],[1,`sub`],[1,`sp`],[`mat-stroked-button`,``,`routerLink`,`/new`,3,`queryParams`],[1,`gl`],[1,`panel`,`stp-wrap`],[`linear`,``,1,`stp`,3,`orientation`,`disableRipple`],[`label`,`Part`,3,`completed`],[1,`q`],[1,`help`],[1,`pcards`,`big`],[1,`pc`,3,`on`],[`label`,`Option`,3,`completed`],[1,`vgrid`],[`ilValue`,``,3,`k`,`v`,`state`,`tip`],[1,`nav`],[`mat-button`,``,`matStepperPrevious`,``],[`label`,`Limits`,3,`completed`],[1,`pcards`],[1,`muted`,`small`],[`mat-flat-button`,``,`matStepperNext`,``,3,`disabled`],[`label`,`Allowed`,3,`completed`],[1,`lim`],[1,`legend`,2,`margin-top`,`14px`],[1,`on`],[1,`off`],[1,`blocked`],[`label`,`Send`],[`appearance`,`outline`,2,`width`,`100%`],[`matInput`,``,3,`ngModelChange`,`ngModel`],[`matInput`,``,`rows`,`3`,`placeholder`,`Why is this rule needed?`,3,`ngModelChange`,`ngModel`],[`mat-stroked-button`,``,3,`click`],[`mat-flat-button`,``,3,`click`],[1,`panel`,`prev`],[1,`ch`],[1,`ic`,`dark`],[1,`pv`],[1,`pl`],[1,`k`],[1,`muted`],[1,`eyebrow`,2,`margin-top`,`18px`],[1,`eff`],[1,`num`,`muted2`],[1,`arrow`],[1,`num`],[1,`delta`],[1,`alert`,2,`margin-top`,`12px`],[1,`alert`,`info`,2,`margin-top`,`12px`],[1,`alert`,`ok`,2,`margin-top`,`12px`],[1,`pc`,3,`click`],[1,`pic`],[`ilValue`,``,3,`click`,`k`,`v`,`state`,`tip`],[1,`row`,2,`gap`,`10px`,`width`,`100%`,`flex-wrap`,`nowrap`],[1,`pic`,`sm`],[1,`ck`],[1,`row`,2,`margin-bottom`,`10px`],[1,`ic`,`sm`],[1,`lt`],[`ilValue`,``,`size`,`sm`,3,`k`,`v`,`state`,`tip`],[`ilValue`,``,`size`,`sm`,3,`click`,`k`,`v`,`state`,`tip`],[1,`small`],[3,`routerLink`]],template:function(e,t){if(e&1){let r=bf();ie(0,`div`,1)(1,`header`,2)(2,`span`,3)(3,`mat-icon`),j(4,`route`),K()(),ie(5,`div`,4)(6,`h1`),j(7,`Guided rule`),K(),ie(8,`div`,5),j(9,`Five short steps`),K()(),en$1(10,`span`,6),ie(11,`a`,7)(12,`mat-icon`),j(13,`edit_note`),K(),j(14,`Full editor`),K()(),ie(15,`div`,8)(16,`div`,9)(17,`mat-stepper`,10,0)(19,`mat-step`,11)(20,`p`,12),j(21,`Which part does the customer pick first?`),K(),ie(22,`p`,13),j(23,`The rule starts here`),K(),ie(24,`div`,14),vr(25,yn,8,6,`button`,15,nn),K()(),ie(27,`mat-step`,16)(28,`p`,12),j(29),K(),ie(30,`div`,17),vr(31,xn,1,4,`button`,18,MI),K(),ie(33,`div`,19)(34,`button`,20),j(35,`Back`),K()()(),ie(36,`mat-step`,21)(37,`p`,12),j(38),K(),ie(39,`p`,13),j(40,`Pick one or more`),K(),ie(41,`div`,22),vr(42,Cn,11,7,`button`,15,nn),K(),ie(44,`div`,19)(45,`button`,20),j(46,`Back`),K(),en$1(47,`span`,6),ie(48,`span`,23),j(49),K(),ie(50,`button`,24),j(51,`Next`),K()()(),ie(52,`mat-step`,25)(53,`p`,12),j(54),K(),ie(55,`p`,13),j(56,`Select every option that works`),K(),vr(57,kn,12,6,`div`,26,MI),ie(59,`div`,27)(60,`span`),en$1(61,`i`,28),j(62,`Works`),K(),ie(63,`span`),en$1(64,`i`,29),j(65,`Not offered`),K(),ie(66,`span`),en$1(67,`i`,30),j(68,`Already blocked by another rule`),K()(),ie(69,`div`,19)(70,`button`,20),j(71,`Back`),K(),en$1(72,`span`,6),ce(73,wn,2,0,`span`,23),ie(74,`button`,24),j(75,`Next`),K()()(),ie(76,`mat-step`,31)(77,`p`,12),j(78,`Name it and send it for review`),K(),ie(79,`p`,13),j(80,`Mei Lin reviews it before it goes live`),K(),ie(81,`mat-form-field`,32)(82,`mat-label`),j(83,`Rule name`),K(),ie(84,`input`,33),hS(),Li(`ngModelChange`,function(h){return t.patch({name:h})}),K()(),ie(85,`mat-form-field`,32)(86,`mat-label`),j(87,`Note for the reviewer (optional)`),K(),ie(88,`textarea`,34),hS(),My(`ngModelChange`,function(h){return ba(r),l0(t.note,h)||(t.note=h),ya(h)}),K()(),ie(89,`div`,19)(90,`button`,20),j(91,`Back`),K(),en$1(92,`span`,6),ie(93,`button`,35),Li(`click`,function(){return t.finish(`draft`)}),j(94,`Save draft`),K(),ie(95,`button`,36),Li(`click`,function(){return t.finish(`review`)}),j(96,`Send for review`),K()()()()(),ie(97,`aside`,37)(98,`div`,38)(99,`span`,39)(100,`mat-icon`),j(101,`visibility`),K()(),ie(102,`h2`),j(103,`Your rule so far`),K()(),ie(104,`div`,40)(105,`div`,41)(106,`span`,42),j(107,`When a customer picks`),K(),ce(108,In,2,2,`b`)(109,En,4,1)(110,Nn,2,0,`span`,43),K(),ie(111,`div`,41)(112,`span`,42),j(113,`They can only have`),K(),vr(114,zn,4,2,`div`,null,_n),ce(116,Tn,2,1,`span`,43),K()(),ie(117,`div`,44),j(118,`Buildable laptops`),K(),ie(119,`div`,45)(120,`span`,46),j(121),K(),ie(122,`mat-icon`,47),j(123,`arrow_forward`),K(),ie(124,`span`,48),j(125),K(),en$1(126,`span`,6),ce(127,Dn,2,1,`span`,49),K(),ce(128,On,7,1,`div`,50)(129,Rn,7,1,`div`,51)(130,Fn,5,0,`div`,52),K()()()}e&2&&(_(11),uc(`queryParams`,t.d().anchor.v?g0(22,vn,t.d().anchor.f,t.d().anchor.v):m0(25,bn)),_(6),uc(`orientation`,`horizontal`)(`disableRipple`,!0),_(2),uc(`completed`,!!t.d().anchor.f),_(6),_r(t.store.A()),_(2),uc(`completed`,!!t.d().anchor.v),_(2),rt(`Which `,t.part().n.toLowerCase(),`?`),_(2),_r(t.part().v),_(5),uc(`completed`,t.lim().length>0),_(2),rt(`Which parts does `,t.d().anchor.v,` limit?`),_(4),_r(t.others()),_(7),rt(``,t.lim().length,` selected`),_(),uc(`disabled`,!t.lim().length),_(2),uc(`completed`,t.store.limited(t.d()).length>0),_(2),rt(`What works with `,t.d().anchor.v,`?`),_(3),_r(t.lim()),_(16),le(t.store.limited(t.d()).length?-1:73),_(),uc(`disabled`,!t.store.limited(t.d()).length),_(10),uc(`ngModel`,t.d().name||t.store.suggestName(t.d())),bS(),_(4),Ty(`ngModel`,t.note),bS(),_(20),le(t.d().anchor.v?108:t.d().anchor.f?109:110),_(6),_r(t.store.limited(t.d())),_(2),le(t.store.limited(t.d()).length?-1:116),_(5),se(t.before()),_(4),se(t.after()),_(2),le(t.after()!==t.before()?127:-1),_(),le(t.issues().length?128:t.store.limited(t.d()).length&&t.after()===t.before()?129:t.store.limited(t.d()).length?130:-1))},dependencies:[Ut,Vn,Pe,yn$1,Wt,tn,He,$e,Xt,en,x4,up,Gn,Ze,ce$1,Be,Le,qf,Rc,V_],styles:[`.gl[_ngcontent-%COMP%]{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:20px;align-items:start}.stp-wrap[_ngcontent-%COMP%]{padding:6px 8px 18px}.stp[_ngcontent-%COMP%]{background:transparent}.prev[_ngcontent-%COMP%]{position:sticky;top:80px}.prev[_ngcontent-%COMP%]   .ch[_ngcontent-%COMP%]{margin-bottom:6px}.q[_ngcontent-%COMP%]{font:600 20px/1.25 Geist,sans-serif;margin:6px 0;letter-spacing:-.015em}.help[_ngcontent-%COMP%]{color:var(--%NS%mat-sys-on-surface-variant);margin:0 0 18px}.pcards[_ngcontent-%COMP%]{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px}.pc[_ngcontent-%COMP%]{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:14px 16px;border:1px solid #e1e5ea;border-radius:12px;background:var(--%NS%card);color:inherit;font:inherit;text-align:left;cursor:pointer;box-shadow:0 1px 2px #1018280a;transition:box-shadow .12s,border-color .12s}.pc[_ngcontent-%COMP%]:hover{border-color:var(--%NS%line-hover);box-shadow:var(--%NS%shadow-2)}.pc.on[_ngcontent-%COMP%]{border-color:var(--%NS%mat-sys-primary);box-shadow:inset 0 0 0 1px var(--%NS%mat-sys-primary);background:color-mix(in srgb,var(--%NS%mat-sys-primary) 6%,var(--%NS%card))}.pcards.big[_ngcontent-%COMP%]{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}.pcards.big[_ngcontent-%COMP%]   .pc[_ngcontent-%COMP%]{padding:18px 16px 16px;gap:6px}.pic[_ngcontent-%COMP%]{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:var(--%NS%mat-sys-surface-container);color:var(--%NS%mat-sys-on-surface);margin-bottom:6px;transition:background .15s,color .15s}.pic[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:24px;width:24px;height:24px}.pic.sm[_ngcontent-%COMP%]{width:30px;height:30px;border-radius:8px;margin:0}.pic.sm[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:18px;width:18px;height:18px}.pc[_ngcontent-%COMP%]:hover   .pic[_ngcontent-%COMP%]{background:var(--%NS%mat-sys-secondary-container);color:var(--%NS%mat-sys-primary)}.pc.on[_ngcontent-%COMP%]   .pic[_ngcontent-%COMP%]{background:var(--%NS%mat-sys-primary);color:var(--%NS%mat-sys-on-primary)}.ck[_ngcontent-%COMP%]{color:var(--%NS%mat-sys-primary);font-variation-settings:"FILL" 1;font-size:18px;width:18px;height:18px}.nav[_ngcontent-%COMP%]{display:flex;align-items:center;gap:8px;margin-top:24px;padding-top:16px;border-top:1px solid var(--%NS%hair)}.lim[_ngcontent-%COMP%]{padding:12px 0}.lim[_ngcontent-%COMP%] + .lim[_ngcontent-%COMP%]{border-top:1px solid var(--%NS%hair)}.lt[_ngcontent-%COMP%]{font-size:12px;color:var(--%NS%mat-sys-on-surface-variant)}.lt.on[_ngcontent-%COMP%]{color:var(--%NS%mat-sys-primary);font-weight:600}.pv[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:12px;margin-top:10px}.pl[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:3px}.pl[_ngcontent-%COMP%]   .k[_ngcontent-%COMP%]{font-size:12px}.eff[_ngcontent-%COMP%]{display:flex;align-items:center;gap:10px;margin-top:8px}.muted2[_ngcontent-%COMP%]{color:var(--%NS%text-3)}.arrow[_ngcontent-%COMP%]{color:#b0b7c3}.delta[_ngcontent-%COMP%]{font:600 12px/1 Geist,sans-serif;padding:5px 8px;border-radius:5px;background:var(--%NS%bad-bg);color:var(--%NS%mat-sys-error)}@media(max-width:1000px){.gl[_ngcontent-%COMP%]{grid-template-columns:1fr}.prev[_ngcontent-%COMP%]{position:static}}`]})};export{an as Guided};