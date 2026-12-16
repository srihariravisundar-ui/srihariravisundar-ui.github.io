import{t as At}from"./chunk-DSyNRCB9.js";import{i as We$1,n as Ke$1,r as Ue}from"./chunk-hvC0VASR.js";import{a as L,c as Ot,d as Vt,f as jt,i as It,l as Pt,n as Bt,o as Lt,p as zt,r as Ht,s as Nt,t as At$1,u as Ut}from"./chunk-DCsQh4yo.js";import{$ as tt,$r as vc,$t as Rc,A as Wt,Bn as be,Br as qf,C as Be,D as Pe,Dn as _,F as yn,Fn as ar,Fr as ps,Ft as MI,Gr as se,H as mn,Hn as br,Hr as ra$1,Ht as O,It as Mr,J as le$1,Jn as dc,Jt as Qe$1,K as Q,Kr as t5,L as Gn$1,Ln as bS,Lr as q,Mt as Li,Nn as ae,O as Te$1,On as _4,Ot as K,P as w,Pn as an,Pt as ME,Q as He,Qn as f,Qt as R5,R as Ze$1,Rn as ba$1,Rt as My,Sr as le,Tn as Yw,Tt as J$1,U as pt,Un as ce,Ur as rt,V as ht,Vn as bf,Vr as qy,Wt as O6,X as $t,Xn as ee,Yn as de,Yr as uc,Yt as Qf,Z as A,Zn as en,Zr as up,_t as Fn$1,a as So,ai as x5,an as TI,at as An$1,b as T,bt as H,c as et,ci as xy,cr as hS,d as Ht$1,di as ya$1,dn as U_,dt as Ca$1,ei as ve,en as Re,et as $,f as ct,fi as ye,fr as ie,ft as Co,g as ft,gr as ji,gt as Fi,hn as Vi,ii as x,ir as gf,jn as _r,jr as ot,k as Vn,kn as _e,kt as Kv,l as va$1,li as y,ln as Ty,lr as hf,lt as Bi,m as _n,mr as jI,ni as we,on as Te,p as L$1,pn as V,pr as j,pt as Cr,q as Ut$1,qr as tn,qt as P6,ri as wo,rn as Sy,si as xr,t as At$2,ti as vr,tr as g,tt as $_,u as xa$1,un as U,ut as Bo,vr as ke,vt as GT,w as Le,wr as mc,wt as Iy,xr as l0,xt as H_,z as ce$1,zn as bc,zt as N5}from"./main-5I5FEIDC.js";var Mn=new g(`MAT_SORT_DEFAULT_OPTIONS`);var Ke=(()=>{class n{_defaultOptions;_initializedStream=new Bo(1);sortables=/* @__PURE__ */ new Map;_stateChanges=new x;active;start=`asc`;get direction(){return this._direction}set direction(e){this._direction=e}_direction=``;disableClear;disabled=!1;sortChange=new be;initialized=this._initializedStream;constructor(e){this._defaultOptions=e}register(e){this.sortables.set(e.id,e)}deregister(e){this.sortables.delete(e.id)}sort(e){this.active!=e.id?(this.active=e.id,this.direction=e.start?e.start:this.start):this.direction=this.getNextSortDirection(e),this.sortChange.emit({active:this.active,direction:this.direction})}getNextSortDirection(e){if(!e)return``;let a=e?.disableClear??this.disableClear??!!this._defaultOptions?.disableClear,i=$n(e.start||this.start,a),d=i.indexOf(this.direction)+1;return d>=i.length&&(d=0),i[d]}ngOnInit(){this._initializedStream.next()}ngOnChanges(){this._stateChanges.next()}ngOnDestroy(){this._stateChanges.complete(),this._initializedStream.complete()}static ɵfac=function(a){return new(a||n)(wo(Mn,8))};static ɵdir=ae({type:n,selectors:[[``,`matSort`,``]],hostAttrs:[1,`mat-sort`],inputs:{active:[0,`matSortActive`,`active`],start:[0,`matSortStart`,`start`],direction:[0,`matSortDirection`,`direction`],disableClear:[2,`matSortDisableClear`,`disableClear`,Re],disabled:[2,`matSortDisabled`,`disabled`,Re]},outputs:{sortChange:`matSortChange`},exportAs:[`matSort`],features:[br]})}return n})();function $n(n,t){let e=[`asc`,`desc`];return n==`desc`&&e.reverse(),t||e.push(``),e}var Dn=(()=>{class n{_sort=f(Ke,{optional:!0});_columnDef=f(L,{optional:!0});_changeDetectorRef=f(vc);_focusMonitor=f(Qf);_elementRef=f(J$1);_ariaDescriber=f(_4,{optional:!0});_renderChanges;_animationsDisabled=an();_recentlyCleared=ke(null);_sortButton;id;arrowPosition=`after`;start;disabled=!1;get sortActionDescription(){return this._sortActionDescription}set sortActionDescription(e){this._updateSortActionDescription(e)}_sortActionDescription=`Sort`;disableClear;constructor(){f(ot).load(Kv);let e=f(Mn,{optional:!0});this._sort,e?.arrowPosition&&(this.arrowPosition=e?.arrowPosition)}ngOnInit(){!this.id&&this._columnDef&&(this.id=this._columnDef.name),this._sort.register(this),this._renderChanges=ME(this._sort._stateChanges,this._sort.sortChange).subscribe(()=>this._changeDetectorRef.markForCheck()),this._sortButton=this._elementRef.nativeElement.querySelector(`.mat-sort-header-container`),this._updateSortActionDescription(this._sortActionDescription)}ngAfterViewInit(){this._focusMonitor.monitor(this._elementRef,!0).subscribe(()=>{Promise.resolve().then(()=>this._recentlyCleared.set(null))})}ngOnDestroy(){this._focusMonitor.stopMonitoring(this._elementRef),this._sort.deregister(this),this._renderChanges?.unsubscribe(),this._sortButton&&this._ariaDescriber?.removeDescription(this._sortButton,this._sortActionDescription)}_toggleOnInteraction(){if(!this._isDisabled()){let e=this._isSorted(),a=this._sort.direction;this._sort.sort(this),this._recentlyCleared.set(e&&!this._isSorted()?a:null)}}_handleKeydown(e){(e.keyCode===32||e.keyCode===13)&&(e.preventDefault(),this._toggleOnInteraction())}_isSorted(){return this._sort.active==this.id&&(this._sort.direction===`asc`||this._sort.direction===`desc`)}_isDisabled(){return this._sort.disabled||this.disabled}_getAriaSortAttribute(){return this._isSorted()?this._sort.direction==`asc`?`ascending`:`descending`:`none`}_renderArrow(){return!this._isDisabled()||this._isSorted()}_updateSortActionDescription(e){this._sortButton&&(this._ariaDescriber?.removeDescription(this._sortButton,this._sortActionDescription),this._ariaDescriber?.describe(this._sortButton,e)),this._sortActionDescription=e}static ɵfac=function(a){return new(a||n)};static ɵcmp=(function(){let e=[`*`,[[``,`matSortHeaderIcon`,``]]],a=[`*`,`[matSortHeaderIcon]`];function i(l,h){l&1&&(ar(),q(0,`svg`,3),ve(1,`path`,4),$())}function d(l,h){l&1&&(q(0,`div`,2),Qe$1(1,1,null,i,2,0),$())}return ee({type:n,selectors:[[``,`mat-sort-header`,``]],hostAttrs:[1,`mat-sort-header`],hostVars:3,hostBindings:function(h,u){h&1&&Li(`click`,function(){return u._toggleOnInteraction()})(`keydown`,function(S){return u._handleKeydown(S)})(`mouseleave`,function(){return u._recentlyCleared.set(null)}),h&2&&(ye(`aria-sort`,u._getAriaSortAttribute()),de(`mat-sort-header-disabled`,u._isDisabled()))},inputs:{id:[0,`mat-sort-header`,`id`],arrowPosition:`arrowPosition`,start:`start`,disabled:[2,`disabled`,`disabled`,Re],sortActionDescription:`sortActionDescription`,disableClear:[2,`disableClear`,`disableClear`,Re]},exportAs:[`matSortHeader`],ngContentSelectors:a,decls:4,vars:17,consts:[[1,`mat-sort-header-container`,`mat-focus-indicator`],[1,`mat-sort-header-content`],[1,`mat-sort-header-arrow`],[`viewBox`,`0 -960 960 960`,`focusable`,`false`,`aria-hidden`,`true`],[`d`,`M440-240v-368L296-464l-56-56 240-240 240 240-56 56-144-144v368h-80Z`]],template:function(h,u){h&1&&(tn(e),q(0,`div`,0)(1,`div`,1),Qe$1(2),$(),ce(3,d,3,0,`div`,2),$()),h&2&&(de(`mat-sort-header-sorted`,u._isSorted())(`mat-sort-header-position-before`,u.arrowPosition===`before`)(`mat-sort-header-descending`,u._sort.direction===`desc`)(`mat-sort-header-ascending`,u._sort.direction===`asc`)(`mat-sort-header-recently-cleared-ascending`,u._recentlyCleared()===`asc`)(`mat-sort-header-recently-cleared-descending`,u._recentlyCleared()===`desc`)(`mat-sort-header-animations-disabled`,u._animationsDisabled),ye(`tabindex`,u._isDisabled()?null:0)(`role`,u._isDisabled()?null:`button`),_(3),le(u._renderArrow()?3:-1))},styles:[`.mat-sort-header {
  cursor: pointer;
}

.mat-sort-header-disabled {
  cursor: default;
}

.mat-sort-header-container {
  display: flex;
  align-items: center;
  letter-spacing: normal;
  outline: 0;
}
[mat-sort-header].cdk-keyboard-focused .mat-sort-header-container, [mat-sort-header].cdk-program-focused .mat-sort-header-container {
  border-bottom: var(--%NS%mat-focus-indicator-fallback-border-style, solid) 1px currentColor;
}
.mat-sort-header-container::before {
  margin: calc(calc(var(--%NS%mat-focus-indicator-border-width, 3px) + 4px) * -1);
}

.mat-sort-header-content {
  display: flex;
  align-items: center;
}

.mat-sort-header-position-before {
  flex-direction: row-reverse;
}

@keyframes _mat-sort-header-recently-cleared-ascending {
  from {
    transform: translateY(0);
    opacity: 1;
  }
  to {
    transform: translateY(-25%);
    opacity: 0;
  }
}
@keyframes _mat-sort-header-recently-cleared-descending {
  from {
    transform: translateY(0) rotate(180deg);
    opacity: 1;
  }
  to {
    transform: translateY(25%) rotate(180deg);
    opacity: 0;
  }
}
.mat-sort-header-arrow {
  height: 12px;
  width: 12px;
  position: relative;
  transition: transform 225ms cubic-bezier(0.4, 0, 0.2, 1), opacity 225ms cubic-bezier(0.4, 0, 0.2, 1);
  opacity: 0;
  overflow: visible;
  color: var(--%NS%mat-sort-arrow-color, var(--%NS%mat-sys-on-surface));
}
.mat-sort-header.cdk-keyboard-focused .mat-sort-header-arrow, .mat-sort-header.cdk-program-focused .mat-sort-header-arrow, .mat-sort-header:hover .mat-sort-header-arrow {
  opacity: 0.54;
}
.mat-sort-header .mat-sort-header-sorted .mat-sort-header-arrow {
  opacity: 1;
}
.mat-sort-header-descending .mat-sort-header-arrow {
  transform: rotate(180deg);
}
.mat-sort-header-recently-cleared-ascending .mat-sort-header-arrow {
  transform: translateY(-25%);
}
.mat-sort-header-recently-cleared-ascending .mat-sort-header-arrow {
  transition: none;
  animation: _mat-sort-header-recently-cleared-ascending 225ms cubic-bezier(0.4, 0, 0.2, 1) forwards;
}
.mat-sort-header-recently-cleared-descending .mat-sort-header-arrow {
  transition: none;
  animation: _mat-sort-header-recently-cleared-descending 225ms cubic-bezier(0.4, 0, 0.2, 1) forwards;
}
.mat-sort-header-animations-disabled .mat-sort-header-arrow {
  transition-duration: 0ms;
  animation-duration: 0ms;
}
.mat-sort-header-arrow > svg, .mat-sort-header-arrow [matSortHeaderIcon] {
  width: 24px;
  height: 24px;
  fill: currentColor;
  position: absolute;
  top: 50%;
  left: 50%;
  margin: -12px 0 0 -12px;
  transform: translateZ(0);
}
.mat-sort-header-arrow, [dir=rtl] .mat-sort-header-position-before .mat-sort-header-arrow {
  margin: 0 0 0 6px;
}
.mat-sort-header-position-before .mat-sort-header-arrow, [dir=rtl] .mat-sort-header-arrow {
  margin: 0 6px 0 0;
}
`],encapsulation:2})})()}return n})();var In=(()=>{class n{static ɵfac=function(a){return new(a||n)};static ɵmod=Te({type:n});static ɵinj=we({imports:[Cr]})}return n})();var En=(()=>{class n{labelPosition=`after`;static ɵfac=function(a){return new(a||n)};static ɵcmp=(function(){return ee({type:n,selectors:[[``,`mat-internal-form-field`,``]],hostAttrs:[1,`mdc-form-field`,`mat-internal-form-field`],hostVars:2,hostBindings:function(i,d){i&2&&de(`mdc-form-field--align-end`,d.labelPosition===`before`)},inputs:{labelPosition:`labelPosition`},ngContentSelectors:[`*`],decls:1,vars:0,template:function(i,d){i&1&&(tn(),Qe$1(0))},styles:[`.mat-internal-form-field {
  -moz-osx-font-smoothing: grayscale;
  -webkit-font-smoothing: antialiased;
  display: inline-flex;
  align-items: center;
  vertical-align: middle;
}
.mat-internal-form-field > label, .mat-internal-form-field > .mat-internal-form-field-label {
  margin-left: 0;
  margin-right: auto;
  padding-left: 4px;
  padding-right: 0;
  order: 0;
}
[dir=rtl] .mat-internal-form-field > label, [dir=rtl] .mat-internal-form-field > .mat-internal-form-field-label {
  margin-left: auto;
  margin-right: 0;
  padding-left: 0;
  padding-right: 4px;
}

.mdc-form-field--align-end > label, .mdc-form-field--align-end > .mat-internal-form-field-label {
  margin-left: auto;
  margin-right: 0;
  padding-left: 0;
  padding-right: 4px;
  order: -1;
}
[dir=rtl] .mdc-form-field--align-end .mdc-form-field--align-end label, [dir=rtl] .mdc-form-field--align-end .mdc-form-field--align-end .mat-internal-form-field-label {
  margin-left: 0;
  margin-right: auto;
  padding-left: 4px;
  padding-right: 0;
}
`],encapsulation:2})})()}return n})();var We={color:`accent`,clickAction:`check-indeterminate`,disabledInteractive:!1};var Fn=new g(`mat-checkbox-default-options`,{providedIn:`root`,factory:()=>We});var B=(function(n){return n[n.Init=0]=`Init`,n[n.Checked=1]=`Checked`,n[n.Unchecked=2]=`Unchecked`,n[n.Indeterminate=3]=`Indeterminate`,n})(B||{});var Ye=class{source;checked};var pe=(()=>{class n{_elementRef=f(J$1);_changeDetectorRef=f(vc);_ngZone=f(O);_animationsDisabled=an();_options=f(Fn,{optional:!0});_injector=f(H);_signalFormField=null;focus(){this._inputElement.nativeElement.focus()}_createChangeEvent(e){let a=new Ye;return a.source=this,a.checked=e,a}_getAnimationTargetElement(){return this._inputElement?.nativeElement}_animationClasses={uncheckedToChecked:`mdc-checkbox--anim-unchecked-checked`,uncheckedToIndeterminate:`mdc-checkbox--anim-unchecked-indeterminate`,checkedToUnchecked:`mdc-checkbox--anim-checked-unchecked`,checkedToIndeterminate:`mdc-checkbox--anim-checked-indeterminate`,indeterminateToChecked:`mdc-checkbox--anim-indeterminate-checked`,indeterminateToUnchecked:`mdc-checkbox--anim-indeterminate-unchecked`};ariaLabel=``;ariaLabelledby=null;ariaDescribedby;ariaExpanded;ariaControls;ariaOwns;_uniqueId;id;get inputId(){return`${this.id||this._uniqueId}-input`}required=!1;labelPosition=`after`;name=null;change=new be;indeterminateChange=new be;value;disableRipple=!1;_inputElement;tabIndex;color;disabledInteractive;_onTouched=()=>{};_currentAnimationClass=``;_currentCheckState=B.Init;_controlValueAccessorChangeFn=()=>{};_validatorChangeFn=()=>{};constructor(){f(ot).load(Kv);let e=f(new bc(`tabindex`),{optional:!0});this._options=this._options||We,this.color=this._options.color||We.color,this.tabIndex=e==null?0:parseInt(e)||0,this.id=this._uniqueId=f(xr).getId(`mat-mdc-checkbox-`),this.disabledInteractive=this._options?.disabledInteractive??!1}ngOnChanges(e){e.required&&this._validatorChangeFn()}ngOnInit(){this._signalFormField=this._injector.get(mn,void 0,{optional:!0,self:!0})}ngAfterViewInit(){this._syncIndeterminate(this.indeterminate)}get checked(){return this._checked}set checked(e){e!=this.checked&&(this._checked=e,this._changeDetectorRef.markForCheck())}_checked=!1;get disabled(){return this._disabled}set disabled(e){e!==this.disabled&&(this._disabled=e,this._changeDetectorRef.markForCheck())}_disabled=!1;get indeterminate(){return this._indeterminate()}set indeterminate(e){let a=e!=this._indeterminate();this._indeterminate.set(e),a&&(e?this._transitionCheckState(B.Indeterminate):this._transitionCheckState(this.checked?B.Checked:B.Unchecked),this.indeterminateChange.emit(e)),this._syncIndeterminate(e)}_indeterminate=ke(!1);_isRippleDisabled(){return this.disableRipple||this.disabled}_onLabelTextChange(){this._changeDetectorRef.detectChanges()}writeValue(e){this.checked=!!e}registerOnChange(e){this._controlValueAccessorChangeFn=e}registerOnTouched(e){this._onTouched=e}setDisabledState(e){this.disabled=e}validate(e){return this.required&&e.value!==!0&&!this._signalFormField?{required:!0}:null}registerOnValidatorChange(e){this._validatorChangeFn=e}_transitionCheckState(e){let a=this._currentCheckState,i=this._getAnimationTargetElement();if(!(a===e||!i)&&(this._currentAnimationClass&&i.classList.remove(this._currentAnimationClass),this._currentAnimationClass=this._getAnimationClassForCheckStateTransition(a,e),this._currentCheckState=e,this._currentAnimationClass.length>0)){i.classList.add(this._currentAnimationClass);let d=this._currentAnimationClass;this._ngZone.runOutsideAngular(()=>{setTimeout(()=>{i.classList.remove(d)},1e3)})}}_emitChangeEvent(){this._controlValueAccessorChangeFn(this.checked),this.change.emit(this._createChangeEvent(this.checked)),this._inputElement&&(this._inputElement.nativeElement.checked=this.checked)}toggle(){this.checked=!this.checked,this._controlValueAccessorChangeFn(this.checked)}_handleInputClick(){let e=this._options?.clickAction;!this.disabled&&e!==`noop`?(this.indeterminate&&e!==`check`&&Promise.resolve().then(()=>{this._indeterminate.set(!1),this.indeterminateChange.emit(!1)}),this._checked=!this._checked,this._transitionCheckState(this._checked?B.Checked:B.Unchecked),this._emitChangeEvent()):(this.disabled&&this.disabledInteractive||!this.disabled&&e===`noop`)&&(this._inputElement.nativeElement.checked=this.checked,this._inputElement.nativeElement.indeterminate=this.indeterminate)}_onInteractionEvent(e){e.stopPropagation()}_onBlur(){Promise.resolve().then(()=>{this._onTouched(),this._changeDetectorRef.markForCheck()})}_getAnimationClassForCheckStateTransition(e,a){if(this._animationsDisabled)return``;switch(e){case B.Init:if(a===B.Checked)return this._animationClasses.uncheckedToChecked;if(a==B.Indeterminate)return this._checked?this._animationClasses.checkedToIndeterminate:this._animationClasses.uncheckedToIndeterminate;break;case B.Unchecked:return a===B.Checked?this._animationClasses.uncheckedToChecked:this._animationClasses.uncheckedToIndeterminate;case B.Checked:return a===B.Unchecked?this._animationClasses.checkedToUnchecked:this._animationClasses.checkedToIndeterminate;case B.Indeterminate:return a===B.Checked?this._animationClasses.indeterminateToChecked:this._animationClasses.indeterminateToUnchecked}return``}_syncIndeterminate(e){let a=this._inputElement;a&&(a.nativeElement.indeterminate=e)}_onInputClick(){this._handleInputClick()}_preventBubblingFromLabel(e){e.target&&this._inputElement&&e.target!==this._inputElement.nativeElement&&e.stopPropagation()}static ɵfac=function(a){return new(a||n)};static ɵcmp=(function(){let e=[`input`];return ee({type:n,selectors:[[`mat-checkbox`]],viewQuery:function(d,l){if(d&1&&ji(e,5),d&2){let h;Bi(h=Vi())&&(l._inputElement=h.first)}},hostAttrs:[1,`mat-mdc-checkbox`],hostVars:16,hostBindings:function(d,l){d&2&&(Fi(`id`,l.id),ye(`tabindex`,null)(`aria-label`,null)(`aria-labelledby`,null),An$1(l.color?`mat-`+l.color:`mat-accent`),de(`_mat-animation-noopable`,l._animationsDisabled)(`mdc-checkbox--disabled`,l.disabled)(`mat-mdc-checkbox-disabled`,l.disabled)(`mat-mdc-checkbox-checked`,l.checked)(`mat-mdc-checkbox-disabled-interactive`,l.disabledInteractive))},inputs:{ariaLabel:[0,`aria-label`,`ariaLabel`],ariaLabelledby:[0,`aria-labelledby`,`ariaLabelledby`],ariaDescribedby:[0,`aria-describedby`,`ariaDescribedby`],ariaExpanded:[2,`aria-expanded`,`ariaExpanded`,Re],ariaControls:[0,`aria-controls`,`ariaControls`],ariaOwns:[0,`aria-owns`,`ariaOwns`],id:`id`,required:[2,`required`,`required`,Re],labelPosition:`labelPosition`,name:`name`,value:`value`,disableRipple:[2,`disableRipple`,`disableRipple`,Re],tabIndex:[2,`tabIndex`,`tabIndex`,i=>i==null?void 0:qy(i)],color:`color`,disabledInteractive:[2,`disabledInteractive`,`disabledInteractive`,Re],checked:[2,`checked`,`checked`,Re],disabled:[2,`disabled`,`disabled`,Re],indeterminate:[2,`indeterminate`,`indeterminate`,Re]},outputs:{change:`change`,indeterminateChange:`indeterminateChange`},exportAs:[`matCheckbox`],features:[mc([{provide:Te$1,useExisting:ra$1(()=>n),multi:!0},{provide:w,useExisting:n,multi:!0}]),br],ngContentSelectors:[`*`],decls:15,vars:23,consts:[[`checkbox`,``],[`input`,``],[`label`,``],[`mat-internal-form-field`,``,3,`click`,`labelPosition`,`for`],[1,`mdc-checkbox`],[`aria-hidden`,`true`,1,`mat-mdc-checkbox-touch-target`],[`type`,`checkbox`,1,`mdc-checkbox__native-control`,3,`blur`,`click`,`change`,`checked`,`indeterminate`,`disabled`,`id`,`required`,`tabIndex`],[`aria-hidden`,`true`,1,`mdc-checkbox__ripple`],[`aria-hidden`,`true`,1,`mdc-checkbox__background`],[`focusable`,`false`,`viewBox`,`0 0 24 24`,1,`mdc-checkbox__checkmark`],[`fill`,`none`,`d`,`M1.73,12.91 8.1,19.28 22.79,4.59`,1,`mdc-checkbox__checkmark-path`],[1,`mdc-checkbox__mixedmark`],[`mat-ripple`,``,`aria-hidden`,`true`,1,`mat-mdc-checkbox-ripple`,`mat-focus-indicator`,3,`matRippleTrigger`,`matRippleDisabled`,`matRippleCentered`],[1,`mat-internal-form-field-label`,`mdc-label`]],template:function(d,l){if(d&1&&(tn(),ie(0,`label`,3),Li(`click`,function(u){return l._preventBubblingFromLabel(u)}),ie(1,`span`,4,0),en(3,`span`,5),ie(4,`input`,6,1),Li(`blur`,function(){return l._onBlur()})(`click`,function(){return l._onInputClick()})(`change`,function(u){return l._onInteractionEvent(u)}),K(),en(6,`span`,7),ie(7,`span`,8),ar(),ie(8,`svg`,9),en(9,`path`,10),K(),Ca$1(),en(10,`span`,11),K(),en(11,`span`,12),K(),ie(12,`span`,13,2),Qe$1(14),K()()),d&2){let h=jI(2);uc(`labelPosition`,l.labelPosition)(`for`,l.inputId),_(4),de(`mdc-checkbox--selected`,l.checked),uc(`checked`,l.checked)(`indeterminate`,l.indeterminate)(`disabled`,l.disabled&&!l.disabledInteractive)(`id`,l.inputId)(`required`,l.required)(`tabIndex`,l.disabled&&!l.disabledInteractive?-1:l.tabIndex),ye(`aria-label`,l.ariaLabel||null)(`aria-labelledby`,l.ariaLabelledby)(`aria-describedby`,l.ariaDescribedby)(`aria-checked`,l.indeterminate?`mixed`:null)(`aria-controls`,l.ariaControls)(`aria-disabled`,l.disabled&&l.disabledInteractive?!0:null)(`aria-expanded`,l.ariaExpanded)(`aria-owns`,l.ariaOwns)(`name`,l.name)(`value`,l.value),_(7),uc(`matRippleTrigger`,h)(`matRippleDisabled`,l.disableRipple||l.disabled)(`matRippleCentered`,!0)}},dependencies:[t5,En],styles:[`.mdc-checkbox {
  display: inline-block;
  position: relative;
  flex: 0 0 18px;
  box-sizing: content-box;
  width: 18px;
  height: 18px;
  line-height: 0;
  white-space: nowrap;
  cursor: pointer;
  vertical-align: bottom;
  padding: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - 18px) / 2);
  margin: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - var(--%NS%mat-checkbox-state-layer-size, 40px)) / 2);
}
.mdc-checkbox:hover > .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-unselected-hover-state-layer-opacity, var(--%NS%mat-sys-hover-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-unselected-hover-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox:hover > .mat-mdc-checkbox-ripple > .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-unselected-hover-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox .mdc-checkbox__native-control:focus + .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-unselected-focus-state-layer-opacity, var(--%NS%mat-sys-focus-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-unselected-focus-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox .mdc-checkbox__native-control:focus ~ .mat-mdc-checkbox-ripple .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-unselected-focus-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox:active > .mdc-checkbox__native-control + .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-unselected-pressed-state-layer-opacity, var(--%NS%mat-sys-pressed-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-unselected-pressed-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox:active > .mdc-checkbox__native-control ~ .mat-mdc-checkbox-ripple .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-unselected-pressed-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox:hover > .mdc-checkbox__native-control:checked + .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-selected-hover-state-layer-opacity, var(--%NS%mat-sys-hover-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-selected-hover-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox:hover > .mdc-checkbox__native-control:checked ~ .mat-mdc-checkbox-ripple .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-selected-hover-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox .mdc-checkbox__native-control:focus:checked + .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-selected-focus-state-layer-opacity, var(--%NS%mat-sys-focus-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-selected-focus-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox .mdc-checkbox__native-control:focus:checked ~ .mat-mdc-checkbox-ripple .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-selected-focus-state-layer-color, var(--%NS%mat-sys-primary));
}
.mdc-checkbox:active > .mdc-checkbox__native-control:checked + .mdc-checkbox__ripple {
  opacity: var(--%NS%mat-checkbox-selected-pressed-state-layer-opacity, var(--%NS%mat-sys-pressed-state-layer-opacity));
  background-color: var(--%NS%mat-checkbox-selected-pressed-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox:active > .mdc-checkbox__native-control:checked ~ .mat-mdc-checkbox-ripple .mat-ripple-element {
  background-color: var(--%NS%mat-checkbox-selected-pressed-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox .mdc-checkbox__native-control ~ .mat-mdc-checkbox-ripple .mat-ripple-element,
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox .mdc-checkbox__native-control + .mdc-checkbox__ripple {
  background-color: var(--%NS%mat-checkbox-unselected-hover-state-layer-color, var(--%NS%mat-sys-on-surface));
}
.mdc-checkbox .mdc-checkbox__native-control {
  position: absolute;
  margin: 0;
  padding: 0;
  opacity: 0;
  cursor: inherit;
  z-index: 1;
  width: var(--%NS%mat-checkbox-state-layer-size, 40px);
  height: var(--%NS%mat-checkbox-state-layer-size, 40px);
  top: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - var(--%NS%mat-checkbox-state-layer-size, 40px)) / 2);
  right: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - var(--%NS%mat-checkbox-state-layer-size, 40px)) / 2);
  left: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - var(--%NS%mat-checkbox-state-layer-size, 40px)) / 2);
}

.mdc-checkbox--disabled {
  cursor: default;
  pointer-events: none;
}

.mdc-checkbox__background {
  display: inline-flex;
  position: absolute;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  width: 18px;
  height: 18px;
  border: 2px solid currentColor;
  border-radius: 2px;
  background-color: transparent;
  pointer-events: none;
  will-change: background-color, border-color;
  transition: background-color 90ms cubic-bezier(0.4, 0, 0.6, 1), border-color 90ms cubic-bezier(0.4, 0, 0.6, 1);
  -webkit-print-color-adjust: exact;
  color-adjust: exact;
  border-color: var(--%NS%mat-checkbox-unselected-icon-color, var(--%NS%mat-sys-on-surface-variant));
  top: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - 18px) / 2);
  left: calc((var(--%NS%mat-checkbox-state-layer-size, 40px) - 18px) / 2);
}

.mdc-checkbox__native-control:enabled:checked ~ .mdc-checkbox__background,
.mdc-checkbox__native-control:enabled:indeterminate ~ .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-selected-icon-color, var(--%NS%mat-sys-primary));
  background-color: var(--%NS%mat-checkbox-selected-icon-color, var(--%NS%mat-sys-primary));
}

.mdc-checkbox--disabled .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-disabled-unselected-icon-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) 38%, transparent));
}
@media (forced-colors: active) {
  .mdc-checkbox--disabled .mdc-checkbox__background {
    border-color: GrayText;
  }
}

.mdc-checkbox__native-control:disabled:checked ~ .mdc-checkbox__background,
.mdc-checkbox__native-control:disabled:indeterminate ~ .mdc-checkbox__background {
  background-color: var(--%NS%mat-checkbox-disabled-selected-icon-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) 38%, transparent));
  border-color: transparent;
}
@media (forced-colors: active) {
  .mdc-checkbox__native-control:disabled:checked ~ .mdc-checkbox__background,
  .mdc-checkbox__native-control:disabled:indeterminate ~ .mdc-checkbox__background {
    border-color: GrayText;
  }
}

.mdc-checkbox:hover > .mdc-checkbox__native-control:not(:checked) ~ .mdc-checkbox__background,
.mdc-checkbox:hover > .mdc-checkbox__native-control:not(:indeterminate) ~ .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-unselected-hover-icon-color, var(--%NS%mat-sys-on-surface));
  background-color: transparent;
}

.mdc-checkbox:hover > .mdc-checkbox__native-control:checked ~ .mdc-checkbox__background,
.mdc-checkbox:hover > .mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-selected-hover-icon-color, var(--%NS%mat-sys-primary));
  background-color: var(--%NS%mat-checkbox-selected-hover-icon-color, var(--%NS%mat-sys-primary));
}

.mdc-checkbox__native-control:focus:focus:not(:checked) ~ .mdc-checkbox__background,
.mdc-checkbox__native-control:focus:focus:not(:indeterminate) ~ .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-unselected-focus-icon-color, var(--%NS%mat-sys-on-surface));
}

.mdc-checkbox__native-control:focus:focus:checked ~ .mdc-checkbox__background,
.mdc-checkbox__native-control:focus:focus:indeterminate ~ .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-selected-focus-icon-color, var(--%NS%mat-sys-primary));
  background-color: var(--%NS%mat-checkbox-selected-focus-icon-color, var(--%NS%mat-sys-primary));
}

.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox:hover > .mdc-checkbox__native-control ~ .mdc-checkbox__background,
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox .mdc-checkbox__native-control:focus ~ .mdc-checkbox__background,
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__background {
  border-color: var(--%NS%mat-checkbox-disabled-unselected-icon-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) 38%, transparent));
}
@media (forced-colors: active) {
  .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox:hover > .mdc-checkbox__native-control ~ .mdc-checkbox__background,
  .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox .mdc-checkbox__native-control:focus ~ .mdc-checkbox__background,
  .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__background {
    border-color: GrayText;
  }
}
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__native-control:checked ~ .mdc-checkbox__background,
.mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background {
  background-color: var(--%NS%mat-checkbox-disabled-selected-icon-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) 38%, transparent));
  border-color: transparent;
}

.mdc-checkbox__checkmark {
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  left: 0;
  width: 100%;
  opacity: 0;
  transition: opacity 180ms cubic-bezier(0.4, 0, 0.6, 1);
  color: var(--%NS%mat-checkbox-selected-checkmark-color, var(--%NS%mat-sys-on-primary));
}
@media (forced-colors: active) {
  .mdc-checkbox__checkmark {
    color: CanvasText;
  }
}

.mdc-checkbox--disabled .mdc-checkbox__checkmark, .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__checkmark {
  color: var(--%NS%mat-checkbox-disabled-selected-checkmark-color, var(--%NS%mat-sys-surface));
}
@media (forced-colors: active) {
  .mdc-checkbox--disabled .mdc-checkbox__checkmark, .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__checkmark {
    color: GrayText;
  }
}

.mdc-checkbox__checkmark-path {
  transition: stroke-dashoffset 180ms cubic-bezier(0.4, 0, 0.6, 1);
  stroke: currentColor;
  stroke-width: 3.12px;
  stroke-dashoffset: 29.7833385;
  stroke-dasharray: 29.7833385;
}

.mdc-checkbox__mixedmark {
  width: 100%;
  height: 0;
  transform: scaleX(0) rotate(0deg);
  border-width: 1px;
  border-style: solid;
  opacity: 0;
  transition: opacity 90ms cubic-bezier(0.4, 0, 0.6, 1), transform 90ms cubic-bezier(0.4, 0, 0.6, 1);
  border-color: var(--%NS%mat-checkbox-selected-checkmark-color, var(--%NS%mat-sys-on-primary));
}
@media (forced-colors: active) {
  .mdc-checkbox__mixedmark {
    margin: 0 1px;
  }
}

.mdc-checkbox--disabled .mdc-checkbox__mixedmark, .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__mixedmark {
  border-color: var(--%NS%mat-checkbox-disabled-selected-checkmark-color, var(--%NS%mat-sys-surface));
}
@media (forced-colors: active) {
  .mdc-checkbox--disabled .mdc-checkbox__mixedmark, .mdc-checkbox--disabled.mat-mdc-checkbox-disabled-interactive .mdc-checkbox__mixedmark {
    border-color: GrayText;
  }
}

.mdc-checkbox--anim-unchecked-checked .mdc-checkbox__background,
.mdc-checkbox--anim-unchecked-indeterminate .mdc-checkbox__background,
.mdc-checkbox--anim-checked-unchecked .mdc-checkbox__background,
.mdc-checkbox--anim-indeterminate-unchecked .mdc-checkbox__background {
  animation-duration: 180ms;
  animation-timing-function: linear;
}

.mdc-checkbox--anim-unchecked-checked .mdc-checkbox__checkmark-path {
  animation: mdc-checkbox-unchecked-checked-checkmark-path 180ms linear;
  transition: none;
}

.mdc-checkbox--anim-unchecked-indeterminate .mdc-checkbox__mixedmark {
  animation: mdc-checkbox-unchecked-indeterminate-mixedmark 90ms linear;
  transition: none;
}

.mdc-checkbox--anim-checked-unchecked .mdc-checkbox__checkmark-path {
  animation: mdc-checkbox-checked-unchecked-checkmark-path 90ms linear;
  transition: none;
}

.mdc-checkbox--anim-checked-indeterminate .mdc-checkbox__checkmark {
  animation: mdc-checkbox-checked-indeterminate-checkmark 90ms linear;
  transition: none;
}
.mdc-checkbox--anim-checked-indeterminate .mdc-checkbox__mixedmark {
  animation: mdc-checkbox-checked-indeterminate-mixedmark 90ms linear;
  transition: none;
}

.mdc-checkbox--anim-indeterminate-checked .mdc-checkbox__checkmark {
  animation: mdc-checkbox-indeterminate-checked-checkmark 500ms linear;
  transition: none;
}
.mdc-checkbox--anim-indeterminate-checked .mdc-checkbox__mixedmark {
  animation: mdc-checkbox-indeterminate-checked-mixedmark 500ms linear;
  transition: none;
}

.mdc-checkbox--anim-indeterminate-unchecked .mdc-checkbox__mixedmark {
  animation: mdc-checkbox-indeterminate-unchecked-mixedmark 300ms linear;
  transition: none;
}

.mdc-checkbox__native-control:checked ~ .mdc-checkbox__background,
.mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background {
  transition: border-color 90ms cubic-bezier(0, 0, 0.2, 1), background-color 90ms cubic-bezier(0, 0, 0.2, 1);
}
.mdc-checkbox__native-control:checked ~ .mdc-checkbox__background > .mdc-checkbox__checkmark > .mdc-checkbox__checkmark-path,
.mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background > .mdc-checkbox__checkmark > .mdc-checkbox__checkmark-path {
  stroke-dashoffset: 0;
}

.mdc-checkbox__native-control:checked ~ .mdc-checkbox__background > .mdc-checkbox__checkmark {
  transition: opacity 180ms cubic-bezier(0, 0, 0.2, 1), transform 180ms cubic-bezier(0, 0, 0.2, 1);
  opacity: 1;
}
.mdc-checkbox__native-control:checked ~ .mdc-checkbox__background > .mdc-checkbox__mixedmark {
  transform: scaleX(1) rotate(-45deg);
}

.mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background > .mdc-checkbox__checkmark {
  transform: rotate(45deg);
  opacity: 0;
  transition: opacity 90ms cubic-bezier(0.4, 0, 0.6, 1), transform 90ms cubic-bezier(0.4, 0, 0.6, 1);
}
.mdc-checkbox__native-control:indeterminate ~ .mdc-checkbox__background > .mdc-checkbox__mixedmark {
  transform: scaleX(1) rotate(0deg);
  opacity: 1;
}

@keyframes mdc-checkbox-unchecked-checked-checkmark-path {
  0%, 50% {
    stroke-dashoffset: 29.7833385;
  }
  50% {
    animation-timing-function: cubic-bezier(0, 0, 0.2, 1);
  }
  100% {
    stroke-dashoffset: 0;
  }
}
@keyframes mdc-checkbox-unchecked-indeterminate-mixedmark {
  0%, 68.2% {
    transform: scaleX(0);
  }
  68.2% {
    animation-timing-function: cubic-bezier(0, 0, 0, 1);
  }
  100% {
    transform: scaleX(1);
  }
}
@keyframes mdc-checkbox-checked-unchecked-checkmark-path {
  from {
    animation-timing-function: cubic-bezier(0.4, 0, 1, 1);
    opacity: 1;
    stroke-dashoffset: 0;
  }
  to {
    opacity: 0;
    stroke-dashoffset: -29.7833385;
  }
}
@keyframes mdc-checkbox-checked-indeterminate-checkmark {
  from {
    animation-timing-function: cubic-bezier(0, 0, 0.2, 1);
    transform: rotate(0deg);
    opacity: 1;
  }
  to {
    transform: rotate(45deg);
    opacity: 0;
  }
}
@keyframes mdc-checkbox-indeterminate-checked-checkmark {
  from {
    animation-timing-function: cubic-bezier(0.14, 0, 0, 1);
    transform: rotate(45deg);
    opacity: 0;
  }
  to {
    transform: rotate(360deg);
    opacity: 1;
  }
}
@keyframes mdc-checkbox-checked-indeterminate-mixedmark {
  from {
    animation-timing-function: cubic-bezier(0, 0, 0.2, 1);
    transform: rotate(-45deg);
    opacity: 0;
  }
  to {
    transform: rotate(0deg);
    opacity: 1;
  }
}
@keyframes mdc-checkbox-indeterminate-checked-mixedmark {
  from {
    animation-timing-function: cubic-bezier(0.14, 0, 0, 1);
    transform: rotate(0deg);
    opacity: 1;
  }
  to {
    transform: rotate(315deg);
    opacity: 0;
  }
}
@keyframes mdc-checkbox-indeterminate-unchecked-mixedmark {
  0% {
    animation-timing-function: linear;
    transform: scaleX(1);
    opacity: 1;
  }
  32.8%, 100% {
    transform: scaleX(0);
    opacity: 0;
  }
}
.mat-mdc-checkbox {
  display: inline-block;
  position: relative;
  -webkit-tap-highlight-color: transparent;
}
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mat-mdc-checkbox-touch-target,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__native-control,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__ripple,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mat-mdc-checkbox-ripple::before,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__background,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__background > .mdc-checkbox__checkmark,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__background > .mdc-checkbox__checkmark > .mdc-checkbox__checkmark-path,
.mat-mdc-checkbox._mat-animation-noopable > .mat-internal-form-field > .mdc-checkbox > .mdc-checkbox__background > .mdc-checkbox__mixedmark {
  transition: none !important;
  animation: none !important;
}
.mat-mdc-checkbox label {
  cursor: pointer;
}
.mat-mdc-checkbox .mat-internal-form-field {
  color: var(--%NS%mat-checkbox-label-text-color, var(--%NS%mat-sys-on-surface));
  font-family: var(--%NS%mat-checkbox-label-text-font, var(--%NS%mat-sys-body-medium-font));
  line-height: var(--%NS%mat-checkbox-label-text-line-height, var(--%NS%mat-sys-body-medium-line-height));
  font-size: var(--%NS%mat-checkbox-label-text-size, var(--%NS%mat-sys-body-medium-size));
  letter-spacing: var(--%NS%mat-checkbox-label-text-tracking, var(--%NS%mat-sys-body-medium-tracking));
  font-weight: var(--%NS%mat-checkbox-label-text-weight, var(--%NS%mat-sys-body-medium-weight));
}
.mat-mdc-checkbox.mat-mdc-checkbox-disabled.mat-mdc-checkbox-disabled-interactive {
  pointer-events: auto;
}
.mat-mdc-checkbox.mat-mdc-checkbox-disabled.mat-mdc-checkbox-disabled-interactive input {
  cursor: default;
}
.mat-mdc-checkbox.mat-mdc-checkbox-disabled label {
  cursor: default;
}
.mat-mdc-checkbox.mat-mdc-checkbox-disabled .mat-internal-form-field-label {
  color: var(--%NS%mat-checkbox-disabled-label-color, color-mix(in srgb, var(--%NS%mat-sys-on-surface) 38%, transparent));
}
@media (forced-colors: active) {
  .mat-mdc-checkbox.mat-mdc-checkbox-disabled .mat-internal-form-field-label {
    color: GrayText;
  }
}
.mat-mdc-checkbox .mat-internal-form-field-label:empty {
  display: none;
}
.mat-mdc-checkbox .mdc-checkbox__ripple {
  opacity: 0;
}

.mat-mdc-checkbox .mat-mdc-checkbox-ripple,
.mdc-checkbox__ripple {
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  position: absolute;
  border-radius: 50%;
  pointer-events: none;
}
.mat-mdc-checkbox .mat-mdc-checkbox-ripple:not(:empty),
.mdc-checkbox__ripple:not(:empty) {
  transform: translateZ(0);
}

.mat-mdc-checkbox-ripple .mat-ripple-element {
  opacity: 0.1;
}

.mat-mdc-checkbox-touch-target {
  position: absolute;
  top: 50%;
  left: 50%;
  height: var(--%NS%mat-checkbox-touch-target-size, 48px);
  width: var(--%NS%mat-checkbox-touch-target-size, 48px);
  transform: translate(-50%, -50%);
  display: var(--%NS%mat-checkbox-touch-target-display, block);
}

.mat-mdc-checkbox .mat-mdc-checkbox-ripple::before {
  border-radius: 50%;
}

.mdc-checkbox__native-control:focus-visible ~ .mat-focus-indicator::before {
  content: "";
}
`],encapsulation:2})})()}return n})();var qe=(()=>{class n{static ɵfac=function(a){return new(a||n)};static ɵmod=Te({type:n});static ɵinj=we({imports:[pe,Cr]})}return n})();var zn=(()=>{let n=/* @__PURE__ */ new Uint32Array(256);for(let t=0;t<256;t++){let e=t;for(let a=0;a<8;a++)e=e&1?3988292384^e>>>1:e>>>1;n[t]=e>>>0}return n})();var Un=n=>{let t=4294967295;for(let e=0;e<n.length;e++)t=zn[(t^n[e])&255]^t>>>8;return(t^4294967295)>>>0};var Tn=n=>n.replace(/&/g,`&amp;`).replace(/</g,`&lt;`).replace(/>/g,`&gt;`).replace(/"/g,`&quot;`).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,``);var Bn=n=>{let t=``;for(n++;n;){let e=(n-1)%26;t=String.fromCharCode(65+e)+t,n=Math.floor((n-1)/26)}return t};var Ln=(n,t)=>{let e=n.replace(/[\[\]:*?/\\]/g,` `).slice(0,31).trim()||`Sheet`,a=2,i=e;for(;t.has(e.toLowerCase());)e=i.slice(0,28)+` `+a++;return t.add(e.toLowerCase()),e};function jn(n){return`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>${(n.widths??(n.rows[0]??[]).map((i,d)=>Math.min(48,Math.max(10,...n.rows.map(l=>String(l[d]??``).length+2))))).map((i,d)=>`<col min="${d+1}" max="${d+1}" width="${i}" customWidth="1"/>`).join(``)}</cols><sheetData>${n.rows.map((i,d)=>`<row r="${d+1}">${i.map((l,h)=>{let u=Bn(h)+(d+1),R=d===0?` s="1"`:``;return typeof l==`number`?`<c r="${u}"${R}><v>${l}</v></c>`:`<c r="${u}" t="inlineStr"${R}><is><t xml:space="preserve">${Tn(String(l??``))}</t></is></c>`}).join(``)}</row>`).join(``)}</sheetData></worksheet>`}function Hn(n){let t=new TextEncoder,e=[],a=[],i=0;for(let[h,u]of n){let R=t.encode(h),S=t.encode(u),p=Un(S),b=/* @__PURE__ */ new DataView(/* @__PURE__ */ new ArrayBuffer(30));b.setUint32(0,67324752,!0),b.setUint16(4,20,!0),b.setUint16(6,2048,!0),b.setUint16(8,0,!0),b.setUint16(10,0,!0),b.setUint16(12,33,!0),b.setUint32(14,p,!0),b.setUint32(18,S.length,!0),b.setUint32(22,S.length,!0),b.setUint16(26,R.length,!0),b.setUint16(28,0,!0),e.push(new Uint8Array(b.buffer),R,S);let _=/* @__PURE__ */ new DataView(/* @__PURE__ */ new ArrayBuffer(46));_.setUint32(0,33639248,!0),_.setUint16(4,20,!0),_.setUint16(6,20,!0),_.setUint16(8,2048,!0),_.setUint16(10,0,!0),_.setUint16(12,0,!0),_.setUint16(14,33,!0),_.setUint32(16,p,!0),_.setUint32(20,S.length,!0),_.setUint32(24,S.length,!0),_.setUint16(28,R.length,!0),_.setUint32(42,i,!0),a.push(new Uint8Array(_.buffer),R),i+=30+R.length+S.length}let d=a.reduce((h,u)=>h+u.length,0),l=/* @__PURE__ */ new DataView(/* @__PURE__ */ new ArrayBuffer(22));return l.setUint32(0,101010256,!0),l.setUint16(8,n.length,!0),l.setUint16(10,n.length,!0),l.setUint32(12,d,!0),l.setUint32(16,i,!0),new Blob([...e,...a,new Uint8Array(l.buffer)],{type:`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`})}function Ze(n){let t=/* @__PURE__ */ new Set,e=n.map(d=>Ln(d.name,t)),a=`http://schemas.openxmlformats.org`,i=`application/vnd.openxmlformats-officedocument.spreadsheetml`;return Hn([[`[Content_Types].xml`,`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="${a}/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${i}.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="${i}.styles+xml"/>${n.map((d,l)=>`<Override PartName="/xl/worksheets/sheet${l+1}.xml" ContentType="${i}.worksheet+xml"/>`).join(``)}</Types>`],[`_rels/.rels`,`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="${a}/package/2006/relationships"><Relationship Id="rId1" Type="${a}/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>`],[`xl/workbook.xml`,`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="${a}/spreadsheetml/2006/main" xmlns:r="${a}/officeDocument/2006/relationships"><sheets>${e.map((d,l)=>`<sheet name="${Tn(d)}" sheetId="${l+1}" r:id="rId${l+1}"/>`).join(``)}</sheets></workbook>`],[`xl/_rels/workbook.xml.rels`,`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="${a}/package/2006/relationships">${e.map((d,l)=>`<Relationship Id="rId${l+1}" Type="${a}/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet${l+1}.xml"/>`).join(``)}<Relationship Id="rId${e.length+1}" Type="${a}/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`],[`xl/styles.xml`,`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="${a}/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`],...n.map((d,l)=>[`xl/worksheets/sheet${l+1}.xml`,jn(d)])])}async function qn(n){let t=new Blob([n]).stream().pipeThrough(new DecompressionStream(`deflate-raw`));return new Uint8Array(await new Response(t).arrayBuffer())}async function Xn(n){let t=new DataView(n),e=new Uint8Array(n),a=/* @__PURE__ */ new Map,i=new TextDecoder,d=-1;for(let u=n.byteLength-22;u>=Math.max(0,n.byteLength-66e3);u--)if(t.getUint32(u,!0)===101010256){d=u;break}if(d<0)throw new Error(`not a zip`);let l=t.getUint16(d+10,!0),h=t.getUint32(d+16,!0);for(let u=0;u<l&&t.getUint32(h,!0)===33639248;u++){let R=t.getUint16(h+10,!0),S=t.getUint32(h+20,!0),p=t.getUint16(h+28,!0),b=t.getUint16(h+30,!0),_=t.getUint16(h+32,!0),z=t.getUint32(h+42,!0),E=i.decode(e.subarray(h+46,h+46+p)),U=z+30+t.getUint16(z+26,!0)+t.getUint16(z+28,!0),w=e.subarray(U,U+S);/\.(xml|rels)$/.test(E)&&a.set(E,R===0?w:R===8?await qn(w):/* @__PURE__ */ new Uint8Array),h+=46+p+b+_}return a}var J=(n,t)=>Array.from(n.getElementsByTagNameNS(`*`,t));var Gn=n=>{let t=n.match(/^[A-Z]+/)?.[0]??`A`,e=0;for(let a of t)e=e*26+a.charCodeAt(0)-64;return e-1};async function Rn(n){let t=await Xn(n),e=new TextDecoder,a=S=>{let p=t.get(S);return p?new DOMParser().parseFromString(e.decode(p),`application/xml`):null},i=a(`xl/workbook.xml`),d=a(`xl/_rels/workbook.xml.rels`),l=a(`xl/sharedStrings.xml`);if(!i)throw new Error(`no workbook`);let h=l?J(l,`si`).map(S=>J(S,`t`).map(p=>p.textContent??``).join(``)):[],u=new Map(d?J(d,`Relationship`).map(S=>[S.getAttribute(`Id`)??``,S.getAttribute(`Target`)??``]):[]),R=[];for(let S of J(i,`sheet`)){let p=S.getAttribute(`r:id`)??S.getAttributeNS(`http://schemas.openxmlformats.org/officeDocument/2006/relationships`,`id`)??``,b=u.get(p)??``;b=b.startsWith(`/`)?b.slice(1):`xl/`+b.replace(/^\.\//,``);let _=a(b);if(!_)continue;let z=[];for(let E of J(_,`row`)){let U=(+(E.getAttribute(`r`)??0)||z.length+1)-1,w=[];for(let L of J(E,`c`)){let q=L.getAttribute(`t`),X=J(L,`v`)[0],f=q===`s`?h[+(X?.textContent??0)]??``:q===`inlineStr`?J(L,`t`).map(T=>T.textContent??``).join(``):X?.textContent??``;w[Gn(L.getAttribute(`r`)??`A1`)]=f}z[U]=Array.from(w,L=>L??``)}R.push({name:S.getAttribute(`name`)??`Sheet`,rows:Array.from(z,E=>E??[])})}return R}function On(n){let t=[],e=[],a=``,i=!1,d=(n.split(`
`)[0].match(/;/g)?.length??0)>(n.split(`
`)[0].match(/,/g)?.length??0)?`;`:`,`;for(let l=0;l<n.length;l++){let h=n[l];i?h===`"`&&n[l+1]===`"`?(a+=`"`,l++):h===`"`?i=!1:a+=h:h===`"`?i=!0:h===d?(e.push(a),a=``):h===`
`||h===`\r`?(h===`\r`&&n[l+1]===`
`&&l++,e.push(a),t.push(e),e=[],a=``):a+=h}return(a||e.length)&&(e.push(a),t.push(e)),[{name:`CSV`,rows:t}]}function Qe(n,t){let e=document.createElement(`a`);e.href=URL.createObjectURL(n),e.download=t,document.body.appendChild(e),e.click(),e.remove(),setTimeout(()=>URL.revokeObjectURL(e.href),1e3)}var ea=(n,t)=>t.key;var ta=(n,t)=>t.id;function na(n,t){if(n&1&&(ie(0,`div`,16)(1,`mat-icon`),j(2,`error`),K(),ie(3,`span`,13),j(4),K()()),n&2){let e=_e(2);_(4),se(e.err())}}function aa(n,t){if(n&1){let e=bf();ie(0,`label`,9),Li(`dragover`,function(i){ba$1(e);let d=_e();return i.preventDefault(),ya$1(d.over.set(!0))})(`dragleave`,function(){ba$1(e);let i=_e();return ya$1(i.over.set(!1))})(`drop`,function(i){ba$1(e);let d=_e();return ya$1(d.drop(i))}),ie(1,`input`,10),Li(`change`,function(i){ba$1(e);let d=_e();return ya$1(d.pick(i))}),K(),ie(2,`mat-icon`),j(3,`table_view`),K(),ie(4,`b`),j(5,`Drop an .xlsx or .csv file`),K(),ie(6,`span`,11),j(7,`or click to choose one`),K()(),ie(8,`div`,12)(9,`b`,13),j(10,`LapCon reads two layouts`),K(),ie(11,`div`,14)(12,`span`,15),j(13,`1`),K(),ie(14,`div`)(15,`b`),j(16,`One row per rule`),K(),ie(17,`span`,11),j(18,`Columns: When, is, And when, is, then one column per part with the options it allows.`),K()()(),ie(19,`div`,14)(20,`span`,15),j(21,`2`),K(),ie(22,`div`)(23,`b`),j(24,`Your old rule sheets`),K(),ie(25,`span`,11),j(26,`First cell names a part, the first row lists its options, each column lists what that option allows.`),K()()(),ie(27,`button`,7),Li(`click`,function(){ba$1(e);let i=_e();return ya$1(i.template())}),ie(28,`mat-icon`),j(29,`download`),K(),j(30,`Download a template`),K()(),ce(31,na,5,1,`div`,16)}if(n&2){let e=_e();de(`over`,e.over()),_(31),le(e.err()?31:-1)}}function ia(n,t){if(n&1&&(ie(0,`mat-option`,24),j(1),K()),n&2){let e=t.$implicit;uc(`value`,e.id),_(),se(e.name)}}function oa(n,t){if(n&1){let e=bf();ie(0,`mat-form-field`,18)(1,`mat-label`),j(2,`Owner of the new drafts`),K(),ie(3,`mat-select`,23),hS(),My(`ngModelChange`,function(i){ba$1(e);let d=_e(2);return l0(d.owner,i)||(d.owner=i),ya$1(i)}),vr(4,ia,2,2,`mat-option`,24,ta),K()()}if(n&2){let e=_e(2);_(3),Ty(`ngModel`,e.owner),bS(),_(),_r(e.pms)}}function ra(n,t){if(n&1&&(ie(0,`span`,29),j(1),K()),n&2){let e=_e().$implicit;_(),rt(`Same as `,e.dup)}}function ca(n,t){if(n&1&&(j(0,` and `),ie(1,`b`),j(2),K(),j(3,` is `),ie(4,`b`),j(5),K()),n&2){let e=t,a=_e(3);_(2),se(a.store.attr(e.f).n),_(3),se(e.v)}}function la(n,t){if(n&1&&(ie(0,`div`,30),j(1),K()),n&2){let e=t.$implicit,a=_e().$implicit,i=_e(2);_(),Sy(``,i.store.attr(e).n,`: `,a.allows[e].join(`, `))}}function sa(n,t){if(n&1&&(ie(0,`div`,31),j(1),K()),n&2){let e=t.$implicit;_(),se(e)}}function da(n,t){if(n&1){let e=bf();ie(0,`label`,25)(1,`mat-checkbox`,26),Li(`change`,function(){let i=ba$1(e).$implicit,d=_e(2);return ya$1(d.flip(i.key))}),K(),ie(2,`div`,27)(3,`div`,28)(4,`b`),j(5),K(),ce(6,ra,2,1,`span`,29),K(),ie(7,`div`,13),j(8,`When `),ie(9,`b`),j(10),K(),j(11,` is `),ie(12,`b`),j(13),K(),ce(14,ca,6,2),K(),vr(15,la,2,2,`div`,30,MI),vr(17,sa,2,1,`div`,31,TI),ie(19,`div`,32),j(20),K()()()}if(n&2){let e,a=t.$implicit,i=_e(2);de(`dim`,!i.on().has(a.key)),_(),uc(`checked`,i.on().has(a.key)),ye(`aria-label`,`Import `+a.name),_(4),se(a.name),_(),le(a.dup?6:-1),_(4),se(i.store.attr(a.anchor.f).n),_(3),se(a.anchor.v),_(),le((e=a.also)?14:-1,e),_(),_r(i.keys(a)),_(2),_r(a.issues),_(3),se(a.src)}}function ma(n,t){n&1&&(ie(0,`div`,21),j(1,`No rules found in this file.`),K())}function ha(n,t){if(n&1&&(ie(0,`div`,30),j(1),K()),n&2){let e=t.$implicit;_(),se(e)}}function pa(n,t){if(n&1&&(ie(0,`details`,22)(1,`summary`,13),j(2),K(),vr(3,ha,2,1,`div`,30,TI),K()),n&2){let e=_e(2);_(2),Sy(``,e.found().skipped.length,` line`,e.found().skipped.length===1?``:`s`,` skipped`),_(),_r(e.found().skipped)}}function ba(n,t){if(n&1){let e=bf();ie(0,`div`,17)(1,`mat-icon`),j(2,`description`),K(),ie(3,`div`)(4,`b`),j(5),K(),ie(6,`span`,11),j(7),K()(),en(8,`span`,3),ie(9,`button`,7),Li(`click`,function(){ba$1(e);let i=_e();return ya$1(i.reset())}),j(10,`Change file`),K()(),ce(11,oa,6,1,`mat-form-field`,18),ie(12,`div`,19),vr(13,da,21,10,`label`,20,ea,!1,ma,2,0,`div`,21),K(),ce(16,pa,5,2,`details`,22)}if(n&2){let e=_e();_(5),se(e.file()),_(2),Iy(``,e.found().rules.length,` rule`,e.found().rules.length===1?``:`s`,` found · `,e.chosen().length,` selected`),_(4),le(e.isAdmin?11:-1),_(2),_r(e.found().rules),_(3),le(e.found().skipped.length?16:-1)}}var re=n=>n.toLowerCase().replace(/(\d)\s*(inches|inch|in\.?|["”″]|'')(?=\s|$)/g,`$1`).replace(/[\s"'”″]+/g,``);var ua=n=>n.split(/[,;|\n]+/).map(t=>t.trim()).filter(Boolean);function _a(n,t,e){let d=[{name:`Rules`,rows:[[`ID`,`Rule`,`Status`,`When`,`is`,`And when`,`is`,...n.map(l=>l.n+` allowed`),`Owner`,`Updated`],...t.map(l=>[l.id,l.name,N5[l.status],e(l.anchor.f).n,l.anchor.v,l.also?.v?e(l.also.f).n:``,l.also?.v??``,...n.map(h=>{let u=l.allows[h.k];return u?.length&&u.length<h.v.length?u.join(`, `):``}),Mr(l.owner).name,l.upd])]}];for(let l of n){let h=t.filter(p=>p.anchor.f===l.k&&!p.also?.v);if(!h.length)continue;let u=l.v.filter(p=>h.some(b=>b.anchor.v===p)),R=n.filter(p=>p.k!==l.k),S=(p,b)=>{let _=null;for(let z of h.filter(E=>E.anchor.v===p)){let E=z.allows[b.k];E?.length&&(_=_?_.filter(U=>E.includes(U)):[...E])}return _?_.join(`, `):``};d.push({name:`By `+l.n,rows:[[l.n,...u],...R.map(p=>[p.n,...u.map(b=>S(b,p))])],widths:[18,...u.map(()=>22)]})}return d.push({name:`Options`,rows:[[`Part`,`Kind`,`Unit`,`Options`],...n.map(l=>[l.n,l.t===`num`?`Numbers`:l.t===`color`?`Colours`:`Words`,l.u??``,l.v.join(`, `)])]}),d}function xa(n){let t=n.find(e=>e.k===`cpu`)??n[0];return[{name:`Rules`,rows:[[`ID`,`Rule`,`Status`,`When`,`is`,`And when`,`is`,...n.map(e=>e.n+` allowed`),`Owner`,`Updated`]]},{name:`By `+t.n,rows:[[t.n,...t.v],...n.filter(e=>e.k!==t.k).map(e=>[e.n,...t.v.map(()=>``)])]},{name:`Options`,rows:[[`Part`,`Kind`,`Unit`,`Options`],...n.map(e=>[e.n,e.t===`num`?`Numbers`:e.t===`color`?`Colours`:`Words`,e.u??``,e.v.join(`, `)])]}]}function ka(n,t,e){let a=p=>{let b=re(String(p??``).replace(/\s*(allowed|only)$/i,``).replace(/^allows?\s*/i,``));return n.find(_=>re(_.n)===b||_.k===b)},i=(p,b)=>p.v.find(_=>re(_)===re(b)||p.u&&re(_)===re(b+p.u)),d=[],l=[],h=(p,b,_,z,E=``)=>{let U=[],w={};for(let[f,T]of z){if(!T.trim()||f.k===b.f||f.k===_?.f)continue;let Y=[];for(let ce of ua(T)){let le=i(f,ce);le?Y.push(le):U.push(`${f.n}: "${ce}" is not an option, skipped`)}Y.length&&Y.length<f.v.length&&(w[f.k]=Y)}Object.keys(w).length||U.push(`Allows everything, so it changes nothing`);let L=f=>f.status!==`retired`&&f.anchor.f===b.f&&f.anchor.v===b.v&&(f.also?.v??``)===(_?.v??``)&&(f.also?.f??``)===(_?.f??``)&&JSON.stringify(Object.keys(f.allows).filter(T=>f.allows[T].length).sort().map(T=>[T,[...f.allows[T]].sort()]))===JSON.stringify(Object.keys(w).sort().map(T=>[T,[...w[T]].sort()])),q=t.find(L)?.id,X=n.find(f=>f.k===b.f)?.n.toLowerCase()??``;d.push({key:`${p}#${d.length}`,name:E||`${b.v}${_?.v?` + `+_.v:``} ${Object.keys(w).map(f=>n.find(T=>T.k===f).n.toLowerCase()).join(` & `)||X}`.trim(),anchor:b,also:_,allows:w,src:p,issues:U,dup:q})},u=p=>(p.rows.find(b=>b.some(_=>String(_??``).trim()))??[]).map(b=>String(b??``).trim().toLowerCase()),R=p=>{let b=u(p),_=b.indexOf(`when`);return _>=0&&b[_+1]===`is`},S=e.some(p=>R(p)&&p.rows.filter(b=>b.some(_=>String(_??``).trim())).length>1);for(let p of e){let b=p.rows.filter(w=>w.some(L=>String(L??``).trim()));if(!b.length)continue;let _=b[0].map(w=>String(w??``).trim()),z=_.map(w=>w.toLowerCase()),E=z.indexOf(`when`);if(S&&/^by /i.test(p.name)&&!(E>=0&&z[E+1]===`is`)){l.push(`Sheet "${p.name}" repeats the Rules sheet, so it was not read again`);continue}if(E>=0&&z[E+1]===`is`){let w=z.indexOf(`and when`),L=z.indexOf(`rule`),q=[E,E+1,w,w>=0?w+1:-1],X=_.map((f,T)=>[T,a(f)]).filter(([f,T])=>!!T&&!q.includes(f));b.slice(1).forEach((f,T)=>{let Y=a(String(f[E]??``)),ce=Y&&i(Y,String(f[E+1]??``));if(!Y||!ce){l.push(`${p.name} row ${T+2}: "${f[E]??``} ${f[E+1]??``}" is not a part and option`);return}let le;if(w>=0&&String(f[w]??``).trim()){let ae=a(String(f[w])),be=ae&&i(ae,String(f[w+1]??``));ae&&be?le={f:ae.k,v:be}:l.push(`${p.name} row ${T+2}: second condition not understood, left out`)}h(`${p.name} row ${T+2}`,{f:Y.k,v:ce},le,X.map(([ae,be])=>[be,String(f[ae]??``)]),L>=0?String(f[L]??``).trim():``)});continue}let U=a(_[0]??``);if(U&&_.slice(1).some(w=>i(U,w.replace(/\s*\(.*\)$/,``)))){_.slice(1).forEach((w,L)=>{let q=i(U,w.replace(/\s*\(.*\)$/,``));if(!q){w&&l.push(`${p.name}: column "${w}" is not a ${U.n.toLowerCase()} option`);return}let X=[];for(let f of b.slice(1)){let T=a(String(f[0]??``));T&&X.push([T,String(f[L+1]??``)])}X.some(([,f])=>f.trim())&&h(`${p.name}, column ${q}`,{f:U.k,v:q},void 0,X)});continue}z[0]!==`part`&&l.push(`Sheet "${p.name}" has no rules in a layout LapCon knows`)}return{rules:d,skipped:l}}var Xe=class n{store=f(Fn$1);ref=f(A);data=f($t,{optional:!0});isAdmin=this.store.user()?.role===`admin`;pms=this.store.active().filter(t=>t.role===`pm`);owner=this.isAdmin?this.pms[0]?.id??``:this.store.user()?.id??``;over=ke(!1);err=ke(``);file=ke(``);got=ke(!1);found=ke({rules:[],skipped:[]});on=ke(/* @__PURE__ */ new Set);chosen=V(()=>this.found().rules.filter(t=>this.on().has(t.key)));keys=t=>Object.keys(t.allows);constructor(){this.data?.file&&this.read(this.data.file)}pick(t){let e=t.target.files?.[0];e&&this.read(e)}drop(t){t.preventDefault(),this.over.set(!1);let e=t.dataTransfer?.files?.[0];e&&this.read(e)}async read(t){this.err.set(``);try{let e=/\.csv$/i.test(t.name)?On(await t.text()):await Rn(await t.arrayBuffer()),a=ka(this.store.A(),this.store.rules(),e);this.found.set(a),this.file.set(t.name),this.got.set(!0),this.on.set(new Set(a.rules.filter(i=>!i.dup&&Object.keys(i.allows).length).map(i=>i.key)))}catch{this.err.set(`That file could not be read. Save it as .xlsx or .csv and try again.`)}}reset(){this.got.set(!1),this.found.set({rules:[],skipped:[]})}flip(t){let e=new Set(this.on());e.has(t)?e.delete(t):e.add(t),this.on.set(e)}template(){Qe(Ze(xa(this.store.A())),`lapcon-rules-template.xlsx`)}go(){let t=this.chosen(),e=this.owner||this.store.user().id,a=this.store.data().next,i=this.file();this.store.change(d=>{t.forEach((l,h)=>d.rules.unshift(U(y({id:`R-`+(a+h),name:l.name,anchor:l.anchor},l.also?{also:l.also}:{}),{allows:l.allows,status:`draft`,owner:e,upd:ps(),ver:1,notes:[{who:d.user,t:ps(),x:`Imported from `+i}]}))),d.next=a+t.length},[`up`,`Imported ${t.length} rule${t.length===1?``:`s`} from ${i}`],`${t.length} draft${t.length===1?``:`s`} imported`),this.ref.close(t.length)}static ɵfac=function(e){return new(e||n)};static ɵcmp=ee({type:n,selectors:[[`il-import`]],decls:24,vars:4,consts:[[1,`sh-h`],[1,`ic`,`dark`],[1,`chs`],[1,`sp`],[`mat-icon-button`,``,`aria-label`,`Close`,3,`click`],[1,`sh-b`],[1,`sh-f`],[`mat-button`,``,3,`click`],[`mat-flat-button`,``,3,`click`,`disabled`],[1,`drop`,3,`dragover`,`dragleave`,`drop`],[`type`,`file`,`accept`,`.xlsx,.csv`,1,`vh-input`,3,`change`],[1,`muted`,`small`],[1,`fmt`],[1,`small`],[1,`fl`],[1,`n`],[`role`,`alert`,1,`alert`],[1,`sum`],[`appearance`,`outline`,`subscriptSizing`,`dynamic`,1,`own`],[`role`,`list`,1,`ir`],[`role`,`listitem`,1,`it`,3,`dim`],[1,`empty`],[1,`skip`],[3,`ngModelChange`,`ngModel`],[3,`value`],[`role`,`listitem`,1,`it`],[3,`change`,`checked`],[1,`itb`],[1,`ith`],[1,`tag`],[1,`small`,`muted`],[1,`small`,`warn-t`],[1,`small`,`src`]],template:function(e,a){e&1&&(ie(0,`header`,0)(1,`span`,1)(2,`mat-icon`),j(3,`upload_file`),K()(),ie(4,`div`)(5,`h2`),j(6,`Import from Excel`),K(),ie(7,`div`,2),j(8,`Rules come in as drafts. Nothing goes live without review.`),K()(),en(9,`span`,3),ie(10,`button`,4),Li(`click`,function(){return a.ref.close()}),ie(11,`mat-icon`),j(12,`close`),K()()(),ie(13,`div`,5),ce(14,aa,32,3)(15,ba,17,7),K(),ie(16,`footer`,6)(17,`button`,7),Li(`click`,function(){return a.ref.close()}),j(18,`Cancel`),K(),en(19,`span`,3),ie(20,`button`,8),Li(`click`,function(){return a.go()}),ie(21,`mat-icon`),j(22,`download_done`),K(),j(23),K()()),e&2&&(_(14),le(a.got()?15:14),_(6),uc(`disabled`,!a.chosen().length),_(3),Sy(`Import `,a.chosen().length||``,` as draft`,a.chosen().length===1?``:`s`))},dependencies:[Vn,yn,Wt,He,x5,up,GT,qf,Rc,qe,pe,Gn$1,Ze$1,ce$1,_n,ft,L$1],styles:[`[_nghost-%COMP%]{display:flex;flex-direction:column;height:100%}.drop[_ngcontent-%COMP%]{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-height:170px;border:1.5px dashed #c5cbd3;border-radius:12px;background:var(--%NS%canvas);cursor:pointer;text-align:center;position:relative}.drop.over[_ngcontent-%COMP%], .drop[_ngcontent-%COMP%]:hover{border-color:var(--%NS%mat-sys-primary);background:color-mix(in srgb,var(--%NS%mat-sys-primary) 5%,var(--%NS%card))}.drop[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:32px;width:32px;height:32px;color:var(--%NS%mat-sys-primary)}.drop[_ngcontent-%COMP%]:focus-within{outline:2px solid var(--%NS%mat-sys-primary);outline-offset:2px}.vh-input[_ngcontent-%COMP%]{position:absolute;inset:0;opacity:0;cursor:pointer}.fmt[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:10px;margin-top:18px;align-items:flex-start}.fl[_ngcontent-%COMP%]{display:flex;gap:10px}.fl[_ngcontent-%COMP%]   div[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:2px}.n[_ngcontent-%COMP%]{width:22px;height:22px;border-radius:6px;background:var(--%NS%canvas);display:grid;place-items:center;font:600 12px/1 var(--%NS%ff-mono);flex:none}.sum[_ngcontent-%COMP%]{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;background:var(--%NS%canvas);margin-bottom:12px}.sum[_ngcontent-%COMP%]   div[_ngcontent-%COMP%]{display:flex;flex-direction:column}.own[_ngcontent-%COMP%]{width:100%;margin-bottom:12px}.ir[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:8px}.it[_ngcontent-%COMP%]{display:flex;gap:6px;align-items:flex-start;padding:10px 12px 10px 4px;border:1px solid var(--%NS%hair);border-radius:10px;cursor:pointer}.it.dim[_ngcontent-%COMP%]{opacity:.6}.itb[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:3px;padding-top:10px;min-width:0}.ith[_ngcontent-%COMP%]{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.src[_ngcontent-%COMP%]{color:var(--%NS%text-3);font-family:var(--%NS%ff-mono);font-size:11px!important}.skip[_ngcontent-%COMP%]{margin-top:12px}.skip[_ngcontent-%COMP%]   summary[_ngcontent-%COMP%]{cursor:pointer;color:var(--%NS%mat-sys-on-surface-variant)}.alert[_ngcontent-%COMP%]{margin-top:14px}`]})};function Pn(n,t,e=`lapcon-rules`){Qe(Ze(_a(n.A(),t,n.attr)),`${e}-${ps()}.xlsx`),n.toast(`Exported ${t.length} rule${t.length===1?``:`s`} to Excel`)}var Je=(n,t)=>t[0];var Ge=(n,t)=>t.k;var fa=(n,t)=>t.id;var ga=(n,t)=>t.v;function ya(n,t){if(n&1){let e=bf();ie(0,`button`,17),Li(`click`,function(){let i=ba$1(e).$implicit,d=_e();return ya$1(d.setView(i[0]))}),ie(1,`mat-icon`),j(2),K(),j(3),K()}if(n&2){let e=t.$implicit,a=t.$index,i=_e();de(`on`,i.view()===e[0]),uc(`matTooltip`,`Shortcut `+(a+1)),ye(`aria-selected`,i.view()===e[0]),_(2),se(e[2]),_(),se(e[1])}}function va(n,t){if(n&1){let e=bf();ie(0,`button`,12),Li(`click`,function(){ba$1(e);let i=_e();return ya$1(i.importNow())}),ie(1,`mat-icon`),j(2,`upload_file`),K(),ie(3,`span`),j(4,`Import rules`),K()()}}function Ca(n,t){n&1&&(ie(0,`button`,14)(1,`mat-icon`),j(2,`add`),K(),j(3,`New rule`),K())}function wa(n,t){if(n&1){let e=bf();ie(0,`button`,31),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.q.set(``))}),ie(1,`mat-icon`),j(2,`close`),K()()}}function Sa(n,t){n&1&&(ie(0,`kbd`,23),j(1,`/`),K())}function Ma(n,t){if(n&1){let e=bf();ie(0,`button`,33),Li(`click`,function(){let i=ba$1(e).$implicit,d=_e(3);return ya$1(d.st.set(i[0]))}),j(1),ie(2,`span`,34),j(3),K()()}if(n&2){let e=t.$implicit,a=_e(3);de(`on`,a.st()===e[0]),ye(`aria-selected`,a.st()===e[0])(`aria-label`,e[1]+`, `+a.stCount()[e[0]]),_(),se(e[1]),_(2),se(a.stCount()[e[0]])}}function Da(n,t){if(n&1&&(ie(0,`div`,24),vr(1,Ma,4,6,`button`,32,Je),K()),n&2){let e=_e(2);_(),_r(e.stOpts)}}function Ia(n,t){if(n&1&&(ie(0,`mat-option`,27),j(1),K()),n&2){let e=t.$implicit;uc(`value`,e.k),_(),se(e.n)}}function Ea(n,t){if(n&1){let e=bf();ie(0,`span`,28),j(1),ie(2,`button`,35),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.owner.set(``))}),ie(3,`mat-icon`,36),j(4,`close`),K()()()}if(n&2){let e=_e(2);_(),rt(`Owner: `,e.pname(e.owner()))}}function Na(n,t){if(n&1){let e=bf();ie(0,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.clear())}),j(1,`Clear`),K()}}function Ta(n,t){if(n&1){let e=bf();ie(0,`div`,18)(1,`mat-form-field`,19)(2,`mat-icon`,20),j(3,`search`),K(),ie(4,`input`,21),hS(),Li(`ngModelChange`,function(i){ba$1(e);let d=_e();return ya$1(d.q.set(i))})(`keydown.escape`,function(i){ba$1(e);let d=_e();return ya$1(d.blur(i))}),K(),ce(5,wa,3,0,`button`,22),ce(6,Sa,2,0,`kbd`,23),K(),ce(7,Da,3,0,`div`,24),en(8,`span`,6),ie(9,`mat-form-field`,25)(10,`mat-select`,26),hS(),Li(`ngModelChange`,function(i){ba$1(e);let d=_e();return ya$1(d.parts.set(i))}),vr(11,Ia,2,2,`mat-option`,27,Ge),K()(),ce(13,Ea,5,1,`span`,28),ie(14,`mat-checkbox`,29),hS(),Li(`ngModelChange`,function(i){ba$1(e);let d=_e();return ya$1(d.mine.set(i))}),j(15,`Only mine`),K(),ce(16,Na,2,0,`button`,30),K()}if(n&2){let e=_e();de(`panelish`,e.view()===`board`),_(4),uc(`ngModel`,e.q()),bS(),_(),le(e.q()?5:-1),_(),le(e.q()?-1:6),_(),le(e.view()===`table`?7:-1),_(3),uc(`ngModel`,e.parts()),bS(),_(),_r(e.store.A()),_(2),le(e.owner()?13:-1),_(),uc(`ngModel`,e.mine()),bS(),_(2),le(e.q()||e.parts().length||e.mine()||e.owner()||e.st()!==`all`?16:-1)}}function Ra(n,t){if(n&1){let e=bf();ie(0,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(3);return ya$1(i.bulk(`review`))}),j(1),K()}if(n&2){let e=_e(3);_(),rt(`Send `,e.bulkSend().length,` for review`)}}function Oa(n,t){if(n&1){let e=bf();ie(0,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(3);return ya$1(i.bulk(`live`))}),j(1),K()}if(n&2){let e=_e(3);_(),rt(`Approve `,e.bulkApprove().length)}}function Pa(n,t){if(n&1){let e=bf();ie(0,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(3);return ya$1(i.bulkDel())}),j(1),K()}if(n&2){let e=_e(3);_(),Sy(`Delete `,e.bulkDelete().length,` draft`,e.bulkDelete().length>1?`s`:``)}}function Aa(n,t){if(n&1){let e=bf();ie(0,`div`,38)(1,`b`),j(2),K(),en(3,`span`,65),ce(4,Ra,2,1,`button`,30),ce(5,Oa,2,1,`button`,30),ce(6,Pa,2,2,`button`,30),ie(7,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.exportNow(i.selected()))}),j(8,`Export to Excel`),K(),en(9,`span`,6),ie(10,`button`,37),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.clearSel())}),j(11,`Clear `),ie(12,`kbd`),j(13,`Esc`),K()()()}if(n&2){let e=_e(2);_(2),rt(``,e.sel().size,` selected`),_(2),le(e.bulkSend().length?4:-1),_(),le(e.bulkApprove().length?5:-1),_(),le(e.bulkDelete().length?6:-1)}}function $a(n,t){if(n&1){let e=bf();ie(0,`th`,66)(1,`mat-checkbox`,67),Li(`change`,function(){ba$1(e);let i=_e(2);return ya$1(i.toggleAll())}),K()()}if(n&2){let e=_e(2);_(),uc(`checked`,e.allSel())(`indeterminate`,e.sel().size>0&&!e.allSel())}}function Va(n,t){if(n&1){let e=bf();ie(0,`td`,68),Li(`click`,function(i){return i.stopPropagation()}),ie(1,`mat-checkbox`,69),Li(`change`,function(){let i=ba$1(e).$implicit,d=_e(2);return ya$1(d.toggle(i.id))}),K()()}if(n&2){let e=t.$implicit,a=_e(2);_(),uc(`checked`,a.sel().has(e.id)),ye(`aria-label`,`Select `+e.name)}}function Fa(n,t){n&1&&(ie(0,`th`,70),j(1,`Rule`),K())}function za(n,t){if(n&1&&(ie(0,`td`,71)(1,`b`),j(2),K(),ie(3,`div`,72),j(4),K()()),n&2){let e=t.$implicit;_(2),se(e.name),_(2),Sy(``,e.id,` · v`,e.ver)}}function Ua(n,t){n&1&&(ie(0,`th`,70),j(1,`Starts with`),K())}function Ba(n,t){if(n&1&&(ie(0,`span`,78),j(1,`+`),K(),j(2)),n&2){let e=_e().$implicit;_(2),rt(``,e.also.v,` `)}}function La(n,t){if(n&1&&j(0),n&2){let e=_e().$implicit,a=_e(2);rt(` and `,a.store.attr(e.also.f).n.toLowerCase(),` `)}}function ja(n,t){if(n&1&&(ie(0,`td`,73)(1,`span`,74)(2,`span`,75)(3,`mat-icon`),j(4),K()(),ie(5,`span`,76)(6,`span`,77),j(7),ce(8,Ba,3,1),K(),ie(9,`span`,72),j(10),ce(11,La,1,1),K()()()()),n&2){let e=t.$implicit,a=_e(2);_(2),ye(`data-p`,a.store.pi(e.anchor.f)),_(2),se(a.store.attr(e.anchor.f).i),_(3),se(e.anchor.v),_(),le(e.also?.v?8:-1),_(2),se(a.store.attr(e.anchor.f).n),_(),le(e.also?.v?11:-1)}}function Ha(n,t){n&1&&(ie(0,`th`,79),j(1,`Only allows`),K())}function qa(n,t){if(n&1&&(ie(0,`div`,82),j(1),K()),n&2){let e=_e().$implicit,a=_e(2);_(),rt(`Makes `,a.clashTxt(e),` impossible`)}}function Xa(n,t){if(n&1&&(ie(0,`td`,80),en(1,`il-limits`,81),ce(2,qa,2,1,`div`,82),K()),n&2){let e=t.$implicit,a=_e(2);_(),uc(`r`,e),_(),le(a.f(e).clash.length?2:-1)}}function Ga(n,t){n&1&&(ie(0,`th`,83),j(1,`Blocks`),K())}function Ka(n,t){if(n&1&&(ie(0,`td`,84)(1,`span`,85)(2,`span`,86),en(3,`i`),K(),ie(4,`span`,87),j(5),K()()()),n&2){let e=t.$implicit,a=_e(2);uc(`matTooltip`,a.f(e).blocks+` of `+a.store.total()+` laptops`),_(3),Co(`width`,a.f(e).blocks/a.store.total()*100,`%`),_(2),se(a.f(e).blocks)}}function Wa(n,t){n&1&&(ie(0,`th`,70),j(1,`Status`),K())}function Ya(n,t){if(n&1&&(ie(0,`td`,88),en(1,`il-status`,89),K()),n&2){let e=t.$implicit,a=_e(2);_(),uc(`s`,e.status)(`clash`,a.f(e).clash.length>0)}}function Za(n,t){n&1&&(ie(0,`th`,70),j(1,`Owner`),K())}function Qa(n,t){if(n&1&&(ie(0,`td`,90)(1,`span`,91),en(2,`il-av`,92),ie(3,`span`,93),j(4),K()()()),n&2){let e=t.$implicit,a=_e(2);_(2),uc(`id`,e.owner),_(2),se(a.pname(e.owner))}}function Ja(n,t){n&1&&(ie(0,`th`,70),j(1,`Updated`),K())}function ei(n,t){if(n&1&&(ie(0,`td`,94),j(1),K()),n&2){let e=t.$implicit,a=_e(2);_(),se(a.fmt(e.upd))}}function ti(n,t){n&1&&en(0,`tr`,95)}function ni(n,t){if(n&1){let e=bf();ie(0,`tr`,96),Li(`click`,function(){let i=ba$1(e).$implicit,d=_e(2);return ya$1(d.open(i))})(`keydown.enter`,function(){let i=ba$1(e).$implicit,d=_e(2);return ya$1(d.open(i))}),K()}if(n&2){let e=t.index,a=_e(2);de(`cur`,e===a.cur()),ye(`id`,`row-`+e)}}function ai(n,t){if(n&1){let e=bf();ie(0,`tr`,97)(1,`td`,98)(2,`div`,99),j(3,`No rules match. `),ie(4,`button`,100),Li(`click`,function(){ba$1(e);let i=_e(2);return ya$1(i.clear())}),j(5,`Clear filters`),K()()()()}if(n&2){let e=_e(2);_(),ye(`colspan`,e.cols.length)}}function ii(n,t){if(n&1){let e=bf();ce(0,Aa,14,4,`div`,38),ie(1,`div`,39)(2,`table`,40),Li(`matSortChange`,function(i){ba$1(e);let d=_e();return ya$1(d.sort.set(i))}),hf(3,41),dc(4,$a,2,2,`th`,42)(5,Va,2,2,`td`,43),gf(),hf(6,44),dc(7,Fa,2,0,`th`,45)(8,za,5,3,`td`,46),gf(),hf(9,47),dc(10,Ua,2,0,`th`,45)(11,ja,12,6,`td`,48),gf(),hf(12,49),dc(13,Ha,2,0,`th`,50)(14,Xa,3,2,`td`,51),gf(),hf(15,52),dc(16,Ga,2,0,`th`,53)(17,Ka,6,4,`td`,54),gf(),hf(18,55),dc(19,Wa,2,0,`th`,45)(20,Ya,2,2,`td`,56),gf(),hf(21,57),dc(22,Za,2,0,`th`,45)(23,Qa,5,2,`td`,58),gf(),hf(24,59),dc(25,Ja,2,0,`th`,45)(26,ei,2,1,`td`,60),gf(),dc(27,ti,1,0,`tr`,61)(28,ni,1,3,`tr`,62)(29,ai,6,1,`tr`,63),K()(),ie(30,`p`,64)(31,`kbd`),j(32,`J`),K(),ie(33,`kbd`),j(34,`K`),K(),j(35,` move · `),ie(36,`kbd`),j(37,`Enter`),K(),j(38,` open · `),ie(39,`kbd`),j(40,`X`),K(),j(41,` select · `),ie(42,`kbd`),j(43,`?`),K(),j(44,` all shortcuts`),K()}if(n&2){let e=_e();le(e.sel().size?0:-1),_(2),uc(`dataSource`,e.sorted()),_(25),uc(`matHeaderRowDef`,e.cols)(`matHeaderRowDefSticky`,!0),_(),uc(`matRowDefColumns`,e.cols)}}function oi(n,t){if(n&1&&(ie(0,`p`,101)(1,`mat-icon`),j(2,`drag_pan`),K(),j(3),K()),n&2){let e=_e(2);_(3),se(e.u()?.role===`lead`?`Drag to Live to approve`:`Drag your drafts to In review`)}}function ri(n,t){if(n&1&&(ie(0,`span`,107)(1,`mat-icon`),j(2,`error`),K(),j(3),K()),n&2){let e=t;ye(`aria-label`,e+` with a clash`),_(3),Sy(``,e,` clash`,e===1?``:`es`)}}function ci(n,t){if(n&1&&(ie(0,`span`,108),j(1),K()),n&2){let e=_e().$implicit,a=_e(2);_(),se(a.blocksIn(e[0]))}}function li(n,t){if(n&1&&(ie(0,`div`,117)(1,`mat-icon`,121),j(2,`error`),K(),ie(3,`span`,93),j(4),K()()),n&2){let e=_e().$implicit,a=_e(3);_(4),rt(`Makes `,a.clashTxt(e),` impossible to build`)}}function si(n,t){if(n&1){let e=bf();ie(0,`article`,112),Li(`click`,function(){let i=ba$1(e).$implicit,d=_e(3);return ya$1(d.cardClick(i))})(`keydown.enter`,function(){let i=ba$1(e).$implicit,d=_e(3);return ya$1(d.open(i))}),ie(1,`div`,113)(2,`b`,114),j(3),K(),ie(4,`span`,115),j(5),K()(),en(6,`il-limits`,116),ce(7,li,5,1,`div`,117),ie(8,`div`,118)(9,`span`,119),j(10,`Blocks `),ie(11,`b`,120),j(12),K()(),en(13,`span`,6),ie(14,`span`,72),j(15),K(),en(16,`il-av`,92),K()()}if(n&2){let e=t.$implicit,a=_e(3);de(`draggable`,a.canDrag(e))(`clash`,a.f(e).clash.length>0),uc(`cdkDragData`,e.id)(`cdkDragDisabled`,!a.canDrag(e)),ye(`aria-label`,e.name),_(3),se(e.name),_(2),se(e.id),_(),uc(`r`,e)(`start`,!0),_(),le(a.f(e).clash.length?7:-1),_(5),se(a.f(e).blocks),_(3),se(a.fmt(e.upd)),_(),uc(`id`,e.owner)}}function di(n,t){if(n&1&&(ie(0,`div`,111),j(1),K()),n&2){let e=_e().$implicit;_(),se(e[0]===`draft`?`No drafts`:`Nothing here`)}}function mi(n,t){if(n&1){let e=bf();ie(0,`section`,103)(1,`div`,104),en(2,`span`,105),ie(3,`b`),j(4),K(),ie(5,`span`,106),j(6),K(),en(7,`span`,6),ce(8,ri,4,3,`span`,107)(9,ci,2,1,`span`,108),K(),ie(10,`div`,109),Li(`cdkDropListDropped`,function(i){ba$1(e);let d=_e(2);return ya$1(d.dropped(i))}),vr(11,si,17,15,`article`,110,fa,!1,di,2,1,`div`,111),K()()}if(n&2){let e,a=t.$implicit,i=_e(2);ye(`aria-label`,a[1]),_(2),An$1(`cdot `+a[0]),_(2),se(a[1]),_(),ye(`aria-label`,i.byStatus(a[0]).length+` rules`),_(),se(i.byStatus(a[0]).length),_(2),le((e=i.clashIn(a[0]))?8:9,e),_(2),uc(`cdkDropListData`,a[0])(`cdkDropListEnterPredicate`,i.canEnter),_(),_r(i.byStatus(a[0]))}}function hi(n,t){if(n&1&&(ce(0,oi,4,1,`p`,101),ie(1,`div`,102),vr(2,mi,14,10,`section`,103,Je),K()),n&2){let e=_e();le(e.canDragAny()?0:-1),_(2),_r(e.columns)}}function pi(n,t){if(n&1){let e=bf();ie(0,`button`,33),Li(`click`,function(){let i=ba$1(e).$implicit,d=_e(2);return ya$1(d.mx.set(i.k))}),ie(1,`mat-icon`),j(2),K(),j(3),K()}if(n&2){let e=t.$implicit,a=_e(2);de(`on`,a.mx()===e.k),ye(`aria-selected`,a.mx()===e.k),_(2),se(e.i),_(),se(e.n)}}function bi(n,t){if(n&1&&(ie(0,`th`,127),j(1),ie(2,`span`,133),j(3),K()()),n&2){let e=t.$implicit,a=_e(2);ye(`colspan`,e.v.length),_(),rt(``,e.n,` `),_(2),Sy(``,a.limitedBy(e.k),` limit`,a.limitedBy(e.k)===1?``:`s`)}}function ui(n,t){if(n&1&&(ie(0,`th`,135),j(1),K()),n&2){let e=t.$implicit,a=t.$index;de(`gs`,a===0),_(),se(e)}}function _i(n,t){if(n&1&&vr(0,ui,2,3,`th`,134,MI),n&2){let e=t.$implicit;_r(e.v)}}function xi(n,t){if(n&1&&(ie(0,`span`,34),j(1),K()),n&2){let e=_e().$implicit;_(),se(e.rules.length)}}function ki(n,t){if(n&1&&(ie(0,`div`,72),j(1),K()),n&2){let e=_e().$implicit;_(),se(e.rules.join(`, `))}}function fi(n,t){n&1&&(ie(0,`div`,72),j(1,`No rule`),K())}function gi(n,t){n&1&&(ie(0,`mat-icon`),j(1,`check`),K())}function yi(n,t){n&1&&en(0,`span`,132)}function vi(n,t){if(n&1&&(ie(0,`td`),ce(1,gi,2,0,`mat-icon`)(2,yi,1,0,`span`,132),K()),n&2){let e=t.$implicit;An$1(e.cls),de(`gs`,e.first),ye(`aria-label`,e.c===`ok`?`allowed`:e.c===`no`?`not allowed`:`no rule`),_(),le(e.c===`ok`?1:e.c===`no`?2:-1)}}function Ci(n,t){if(n&1&&(ie(0,`tr`)(1,`th`,136)(2,`span`,137)(3,`b`),j(4),K(),ce(5,xi,2,1,`span`,34),K(),ce(6,ki,2,1,`div`,72)(7,fi,2,0,`div`,72),K(),vr(8,vi,3,6,`td`,138,TI),K()),n&2){let e=t.$implicit;_(4),se(e.v),_(),le(e.rules.length?5:-1),_(),le(e.rules.length?6:7),_(2),_r(e.cells)}}function wi(n,t){if(n&1&&(ie(0,`td`,139),j(1),K()),n&2){let e=t.$implicit;de(`gs`,e.first),_(),se(e.n||``)}}function Si(n,t){if(n&1){let e=bf();ie(0,`div`,16)(1,`div`,122)(2,`span`,72),j(3,`Starts with`),K(),ie(4,`div`,123),vr(5,pi,4,5,`button`,32,Ge),K(),en(7,`span`,6),ie(8,`mat-checkbox`,29),hS(),Li(`ngModelChange`,function(i){ba$1(e);let d=_e();return ya$1(d.mxRev.set(i))}),j(9,`Include rules in review`),K()(),ie(10,`div`,124)(11,`table`,125)(12,`thead`)(13,`tr`)(14,`th`,126),j(15),ie(16,`div`,72),j(17),K()(),vr(18,bi,4,4,`th`,127,Ge),K(),ie(20,`tr`),vr(21,_i,2,0,null,null,Ge),K()(),ie(23,`tbody`),vr(24,Ci,10,3,`tr`,null,ga),K(),ie(26,`tfoot`)(27,`tr`)(28,`th`,128),j(29,`Not allowed with`),K(),vr(30,wi,2,3,`td`,129,TI),K()()()(),ie(32,`div`,130)(33,`span`)(34,`mat-icon`,131),j(35,`check`),K(),j(36,`Allowed by a rule`),K(),ie(37,`span`),en(38,`span`,132),j(39,`Not allowed`),K(),ie(40,`span`),j(41,`Blank: no rule limits it`),K()()()}if(n&2){let e=_e();_(5),_r(e.store.A()),_(3),uc(`ngModel`,e.mxRev()),bS(),_(7),se(e.store.attr(e.mx()).n),_(2),Sy(``,e.mxRules(),` rule`,e.mxRules()===1?``:`s`),_(),_r(e.others()),_(3),_r(e.others()),_(3),_r(e.matrix()),_(6),_r(e.colNo())}}var An=class n{store=f(Fn$1);router=f(le$1);route=f(Q);u=this.store.user;qp=T(this.route.queryParamMap);view=V(()=>this.qp()?.get(`view`)||`table`);dialog=f(tt);q=ke(``);st=ke(this.route.snapshot.queryParamMap.get(`status`)||`all`);parts=ke([]);mine=ke(this.route.snapshot.queryParamMap.get(`mine`)===`1`);owner=ke(this.route.snapshot.queryParamMap.get(`owner`)||``);sort=ke({active:`upd`,direction:`desc`});sel=ke(/* @__PURE__ */ new Set);cur=ke(-1);mx=ke(`cpu`);mxRev=ke(!0);cols=[`sel`,`name`,`start`,`allows`,`blocks`,`status`,`owner`,`upd`];views=[[`table`,`Table`,`table_rows`],[`board`,`Board`,`view_kanban`],[`matrix`,`Matrix`,`grid_on`]];stOpts=[[`all`,`All`],[`draft`,`Draft`],[`review`,`In review`],[`live`,`Live`]];counts=V(()=>{let t=this.store.rules();return{live:t.filter(e=>e.status===`live`).length,review:t.filter(e=>e.status===`review`).length,draft:t.filter(e=>e.status===`draft`).length}});columns=[[`draft`,`Draft`],[`review`,`In review`],[`live`,`Live`]];lastDrop=0;f=t=>this.store.facts().get(t.id)??{blocks:0,clash:[],share:100};pname=t=>Mr(t).name;fmt=O6;clashTxt=t=>this.f(t).clash.slice(0,3).map(e=>e.v).join(`, `);base=V(()=>{let t=this.q().trim().toLowerCase(),e=this.u(),a=this.parts();return this.store.rules().filter(i=>i.status!==`retired`&&(!this.mine()||i.owner===e?.id)&&(!this.owner()||i.owner===this.owner())&&(!a.length||a.includes(i.anchor.f)||Object.keys(i.allows).some(d=>a.includes(d)))&&(!t||[i.name,i.id,i.anchor.v,i.also?.v??``,...Object.values(i.allows).flat(),Mr(i.owner).name].join(` `).toLowerCase().includes(t)))});list=V(()=>{let t=this.view()===`table`?this.st():`all`;return this.base().filter(e=>t===`all`||e.status===t)});stCount=V(()=>{let t=this.base(),e=a=>t.filter(i=>i.status===a).length;return{all:t.length,draft:e(`draft`),review:e(`review`),live:e(`live`)}});allRules=V(()=>this.store.rules().filter(t=>t.status!==`retired`));clashIn=t=>this.byStatus(t).filter(e=>this.f(e).clash.length).length;colBlock=V(()=>{let t=this.store.all(),e=this.store.live(),a=this.store.total()-this.store.ok(),i={live:`${a} laptops blocked`};for(let d of[`draft`,`review`]){let l=this.store.total()-R5(t,[...e,...this.list().filter(h=>h.status===d)])-a;i[d]=l?`+${l} if all go live`:`blocks nothing new`}return i});blocksIn=t=>this.colBlock()[t];exportNow(t){if(!t.length){this.store.toast(`No rules to export`);return}Pn(this.store,t)}importNow(){So(this.dialog,Xe)?.afterClosed().subscribe(t=>{t&&(this.st.set(`draft`),this.setView(`table`))})}sorted=V(()=>{let t=this.sort(),e=t.direction===`asc`?1:-1,a=[...this.list()];if(!t.direction)return a;let i=d=>t.active===`name`?d.name.toLowerCase():t.active===`start`?this.store.attr(d.anchor.f).n+d.anchor.v:t.active===`blocks`?this.f(d).blocks:t.active===`status`?d.status:t.active===`owner`?d.owner:d.upd+d.id;return a.sort((d,l)=>{let h=i(d),u=i(l);return(h<u?-1:h>u?1:0)*e})});allSel=V(()=>this.sorted().length>0&&this.sorted().every(t=>this.sel().has(t.id)));selected=V(()=>this.store.rules().filter(t=>this.sel().has(t.id)));bulkSend=V(()=>this.selected().filter(t=>this.store.moveOK(t,`review`)));bulkApprove=V(()=>this.selected().filter(t=>this.store.moveOK(t,`live`)));bulkDelete=V(()=>this.selected().filter(t=>t.status===`draft`&&t.owner===this.u()?.id));byStatus=t=>this.list().filter(e=>e.status===t);canDrag=t=>this.columns.some(([e])=>this.store.moveOK(t,e));canDragAny=V(()=>this.list().some(t=>this.canDrag(t)));canEnter=(t,e)=>this.store.moveOK(this.store.rule(t.data),e.data);others=V(()=>this.store.A().filter(t=>t.k!==this.mx()));mxSet=V(()=>this.store.rules().filter(t=>(t.status===`live`||this.mxRev()&&t.status===`review`)&&t.anchor.f===this.mx()&&!t.also?.v));mxRules=V(()=>this.mxSet().length);limitedBy=t=>this.mxSet().filter(e=>e.allows[t]?.length).length;colNo=V(()=>{let t=this.matrix();return t[0]?.cells.map((e,a)=>({first:e.first,n:t.filter(i=>i.cells[a].c===`no`).length}))??[]});matrix=V(()=>{let t=this.store.attr(this.mx()),e=this.store.rules().filter(a=>a.status===`live`||this.mxRev()&&a.status===`review`);return t.v.map(a=>{let i=e.filter(l=>l.anchor.f===t.k&&l.anchor.v===a&&!l.also?.v),d=this.others().flatMap(l=>l.v.map((h,u)=>{let R=i.filter(p=>p.allows[l.k]?.length),S=R.length?R.every(p=>p.allows[l.k].includes(h))?`ok`:`no`:``;return{c:S,cls:S?`m-`+S:``,first:u===0}}));return{v:a,rules:i.map(l=>l.name),cells:d}})});setView(t){this.router.navigate([],{queryParams:{view:t===`table`?null:t},replaceUrl:!0}),this.cur.set(-1)}clear(){this.q.set(``),this.parts.set([]),this.mine.set(!1),this.owner.set(``),this.st.set(`all`)}blur(t){t.target.blur()}clearSel(){this.sel.set(/* @__PURE__ */ new Set)}toggle(t){let e=new Set(this.sel());e.has(t)?e.delete(t):e.add(t),this.sel.set(e)}toggleAll(){this.sel.set(this.allSel()?/* @__PURE__ */ new Set:new Set(this.sorted().map(t=>t.id)))}open(t){this.router.navigateByUrl((this.u()?.role===`lead`&&t.status===`review`?`/review/`:`/rules/`)+t.id)}cardClick(t){Date.now()-this.lastDrop>300&&this.open(t)}dropped(t){if(this.lastDrop=Date.now(),t.previousContainer===t.container)return;let e=this.store.rule(t.item.data),a=t.container.data;if(e){if(this.u()?.role===`lead`&&a===`draft`){this.router.navigateByUrl(`/review/`+e.id),this.store.toast(`Add a short comment to send it back`);return}this.store.setStatus(e.id,a)}}bulk(t){let e=(t===`review`?this.bulkSend():this.bulkApprove()).map(a=>a.id);this.store.change(a=>{for(let i of a.rules)e.includes(i.id)&&(t!==`review`||this.store.limited(i).length)&&(i.status=t,i.upd=(/* @__PURE__ */ new Date()).toISOString().slice(0,10))},[t===`live`?`ok`:`send`,`${t===`live`?`Approved`:`Sent for review`}: ${e.join(`, `)}`],`${e.length} rule${e.length>1?`s`:``} ${t===`live`?`approved`:`sent for review`}`),this.sel.set(/* @__PURE__ */ new Set)}bulkDel(){let t=this.bulkDelete().map(e=>e.id);this.store.change(e=>{e.rules=e.rules.filter(a=>!t.includes(a.id))},[`del`,`Deleted `+t.join(`, `)],`${t.length} draft${t.length>1?`s`:``} deleted`),this.sel.set(/* @__PURE__ */ new Set)}key(t){if(P6(t)||t.metaKey||t.ctrlKey||t.altKey||document.querySelector(`.cdk-overlay-pane mat-dialog-container`)||(t.key===`1`?this.setView(`table`):t.key===`2`?this.setView(`board`):t.key===`3`&&this.setView(`matrix`),this.view()!==`table`))return;let e=this.sorted().length;if(t.key===`j`||t.key===`ArrowDown`&&this.cur()>=0)t.preventDefault(),this.cur.set(Math.min(e-1,this.cur()+1)),this.reveal();else if(t.key===`k`||t.key===`ArrowUp`&&this.cur()>=0)t.preventDefault(),this.cur.set(Math.max(0,this.cur()-1)),this.reveal();else if(t.key===`Enter`&&this.cur()>=0&&!t.target.closest?.(`button,a,tr`)){let a=this.sorted()[this.cur()];a&&this.open(a)}else if(t.key===`x`&&this.cur()>=0){let a=this.sorted()[this.cur()];a&&this.toggle(a.id)}else t.key===`Escape`&&(this.sel.set(/* @__PURE__ */ new Set),this.cur.set(-1))}reveal(){setTimeout(()=>document.getElementById(`row-`+this.cur())?.scrollIntoView({block:`nearest`}))}static ɵfac=function(e){return new(e||n)};static ɵcmp=ee({type:n,selectors:[[`ng-component`]],hostBindings:function(e,a){e&1&&Li(`keydown`,function(d){return a.key(d)},Yw)},decls:38,vars:13,consts:[[`xl`,`matMenu`],[1,`page`],[1,`ph`],[1,`hic`],[1,`title`],[1,`sub`],[1,`sp`],[`role`,`tablist`,`aria-label`,`View`,1,`seg`,`boxed`],[`role`,`tab`,3,`on`,`matTooltip`],[`mat-stroked-button`,``,`aria-label`,`Excel: import or export`,3,`matMenuTriggerFor`],[`iconPositionEnd`,``],[`xPosition`,`before`],[`mat-menu-item`,``,3,`click`],[`mat-menu-item`,``],[`mat-flat-button`,``,`routerLink`,`/new`,`matTooltip`,`Shortcut N`],[1,`filters`,`dense`,3,`panelish`],[1,`panel`,`flush`],[`role`,`tab`,3,`click`,`matTooltip`],[1,`filters`,`dense`],[`appearance`,`outline`,`subscriptSizing`,`dynamic`,1,`q`],[`matPrefix`,``],[`matInput`,``,`id`,`q`,`placeholder`,`Search rules`,`aria-label`,`Search rules`,3,`ngModelChange`,`keydown.escape`,`ngModel`],[`matSuffix`,``,`mat-icon-button`,``,`aria-label`,`Clear search`],[`matSuffix`,``,2,`margin-right`,`10px`],[`role`,`tablist`,`aria-label`,`Status`,1,`seg`],[`appearance`,`outline`,`subscriptSizing`,`dynamic`,2,`width`,`190px`],[`multiple`,``,`placeholder`,`All parts`,`aria-label`,`Parts`,3,`ngModelChange`,`ngModel`],[3,`value`],[1,`tag`,`brand`,2,`height`,`30px`,`padding-right`,`4px`],[3,`ngModelChange`,`ngModel`],[`mat-button`,``],[`matSuffix`,``,`mat-icon-button`,``,`aria-label`,`Clear search`,3,`click`],[`role`,`tab`,3,`on`],[`role`,`tab`,3,`click`],[1,`sc`],[`aria-label`,`Clear owner filter`,1,`link`,2,`display`,`grid`,`place-items`,`center`,`width`,`22px`,`color`,`inherit`,3,`click`],[2,`font-size`,`15px`,`width`,`15px`,`height`,`15px`],[`mat-button`,``,3,`click`],[`role`,`region`,`aria-label`,`Selected rules`,1,`bulk`],[1,`tablewrap`],[`mat-table`,``,`matSort`,``,`aria-label`,`Rules`,3,`matSortChange`,`dataSource`],[`matColumnDef`,`sel`],[`mat-header-cell`,``,`style`,`width:44px`,4,`matHeaderCellDef`],[`mat-cell`,``,3,`click`,4,`matCellDef`],[`matColumnDef`,`name`],[`mat-header-cell`,``,`mat-sort-header`,``,4,`matHeaderCellDef`],[`mat-cell`,``,`class`,`nm`,4,`matCellDef`],[`matColumnDef`,`start`],[`mat-cell`,``,`class`,`stc`,4,`matCellDef`],[`matColumnDef`,`allows`],[`mat-header-cell`,``,4,`matHeaderCellDef`],[`mat-cell`,``,`style`,`max-width:320px`,4,`matCellDef`],[`matColumnDef`,`blocks`],[`mat-header-cell`,``,`mat-sort-header`,``,`arrowPosition`,`before`,`style`,`text-align:right`,4,`matHeaderCellDef`],[`mat-cell`,``,`style`,`text-align:right`,3,`matTooltip`,4,`matCellDef`],[`matColumnDef`,`status`],[`mat-cell`,``,4,`matCellDef`],[`matColumnDef`,`owner`],[`mat-cell`,``,`class`,`nw`,4,`matCellDef`],[`matColumnDef`,`upd`],[`mat-cell`,``,`class`,`muted small`,`style`,`white-space:nowrap`,4,`matCellDef`],[`mat-header-row`,``,4,`matHeaderRowDef`,`matHeaderRowDefSticky`],[`mat-row`,``,`class`,`clickable`,`tabindex`,`0`,3,`cur`,`click`,`keydown.enter`,4,`matRowDef`,`matRowDefColumns`],[`class`,`mat-mdc-row`,4,`matNoDataRow`],[1,`muted`,`small`,`hint`],[1,`sep`],[`mat-header-cell`,``,2,`width`,`44px`],[`aria-label`,`Select all`,3,`change`,`checked`,`indeterminate`],[`mat-cell`,``,3,`click`],[3,`change`,`checked`],[`mat-header-cell`,``,`mat-sort-header`,``],[`mat-cell`,``,1,`nm`],[1,`muted`,`small`],[`mat-cell`,``,1,`stc`],[1,`sw`],[1,`ic`,`sm`],[1,`swt`],[1,`swv`],[1,`plus`],[`mat-header-cell`,``],[`mat-cell`,``,2,`max-width`,`320px`],[3,`r`],[1,`warn-t`,`small`],[`mat-header-cell`,``,`mat-sort-header`,``,`arrowPosition`,`before`,2,`text-align`,`right`],[`mat-cell`,``,2,`text-align`,`right`,3,`matTooltip`],[1,`blk`],[1,`bar`,`thin`],[1,`tnum`],[`mat-cell`,``],[3,`s`,`clash`],[`mat-cell`,``,1,`nw`],[1,`row`,2,`flex-wrap`,`nowrap`],[3,`id`],[1,`small`],[`mat-cell`,``,1,`muted`,`small`,2,`white-space`,`nowrap`],[`mat-header-row`,``],[`mat-row`,``,`tabindex`,`0`,1,`clickable`,3,`click`,`keydown.enter`],[1,`mat-mdc-row`],[1,`mat-mdc-cell`],[1,`empty`,2,`margin`,`16px 0`],[1,`link`,3,`click`],[1,`dh`,`muted`,`small`],[`cdkDropListGroup`,``,1,`board`],[1,`col`],[1,`colh`],[1,`cdot`],[1,`cnt`],[1,`cc`],[1,`cb`,`muted`,`small`],[`cdkDropList`,``,`cdkDropListSortingDisabled`,``,1,`drop`,3,`cdkDropListDropped`,`cdkDropListData`,`cdkDropListEnterPredicate`],[`cdkDrag`,``,`tabindex`,`0`,1,`card`,3,`cdkDragData`,`cdkDragDisabled`,`draggable`,`clash`],[1,`empty`,`small`],[`cdkDrag`,``,`tabindex`,`0`,1,`card`,3,`click`,`keydown.enter`,`cdkDragData`,`cdkDragDisabled`],[1,`row`,2,`flex-wrap`,`nowrap`,`align-items`,`flex-start`],[1,`grow`],[1,`muted`,`small`,`tnum`],[3,`r`,`start`],[1,`alert`,2,`padding`,`6px 8px`],[1,`foot`],[1,`small`,`muted`],[1,`tnum`,2,`color`,`var(--mat-sys-on-surface)`],[2,`font-size`,`16px`,`width`,`16px`,`height`,`16px`],[1,`toolbar`],[`role`,`tablist`,`aria-label`,`Starting part`,1,`seg`],[2,`overflow`,`auto`],[`aria-label`,`Rule matrix`,1,`mx`],[`rowspan`,`2`,1,`corner`],[1,`grp`],[1,`rh`,`muted`,`small`],[1,`ft`,3,`gs`],[1,`legend`,2,`padding`,`12px 16px`,`border-top`,`1px solid var(--hair)`],[1,`ok-i`],[1,`no`],[1,`gc`],[1,`vh`,3,`gs`],[1,`vh`],[1,`rh`],[1,`rhb`],[3,`class`,`gs`],[1,`ft`]],template:function(e,a){if(e&1&&(ie(0,`div`,1)(1,`header`,2)(2,`span`,3)(3,`mat-icon`),j(4,`rule`),K()(),ie(5,`div`,4)(6,`h1`),j(7,`Rules`),K(),ie(8,`div`,5),j(9),K()(),en(10,`span`,6),ie(11,`div`,7),vr(12,ya,4,6,`button`,8,Je),K(),ie(14,`button`,9)(15,`mat-icon`),j(16,`table_view`),K(),j(17,`Excel`),ie(18,`mat-icon`,10),j(19,`expand_more`),K()(),ie(20,`mat-menu`,11,0)(22,`button`,12),Li(`click`,function(){return a.exportNow(a.list())}),ie(23,`mat-icon`),j(24,`download`),K(),ie(25,`span`),j(26),K()(),ie(27,`button`,12),Li(`click`,function(){return a.exportNow(a.allRules())}),ie(28,`mat-icon`),j(29,`download`),K(),ie(30,`span`),j(31),K()(),ce(32,va,5,0,`button`,13),K(),ce(33,Ca,4,0,`button`,14),K(),ce(34,Ta,17,10,`div`,15),ce(35,ii,45,5),ce(36,hi,4,1),ce(37,Si,42,4,`div`,16),K()),e&2){let i=jI(21);_(9),xy(``,a.counts().live,` live · `,a.counts().review,` in review · `,a.counts().draft,` draft`,a.counts().draft===1?``:`s`),_(3),_r(a.views),_(2),uc(`matMenuTriggerFor`,i),_(12),rt(`Export `,a.list().length,` shown`),_(5),rt(`Export all `,a.allRules().length),_(),le(a.u()?.role===`pm`||a.u()?.role===`admin`?32:-1),_(),le(a.u()?.role===`pm`?33:-1),_(),le(a.view()!==`matrix`?34:-1),_(),le(a.view()===`table`?35:-1),_(),le(a.view()===`board`?36:-1),_(),le(a.view()===`matrix`?37:-1)}},dependencies:[Ut$1,Vn,Pe,yn,Wt,Ut,Nt,It,zt,At$1,Ot,Lt,Ht,Pt,Bt,Vt,jt,In,Ke,Dn,qe,pe,x5,up,GT,At,Gn$1,Ze$1,ht,pt,Be,Le,_n,ft,L$1,qf,Rc,Ht$1,ct,Ue,Ke$1,We$1,U_,H_,$_,xa$1,et,At$2,va$1],styles:[`.seg.boxed[_ngcontent-%COMP%]   button[_ngcontent-%COMP%]{display:inline-flex;align-items:center;gap:6px}.seg.boxed[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:18px;width:18px;height:18px}.filters[_ngcontent-%COMP%]{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px}.q[_ngcontent-%COMP%]{width:300px}.bulk[_ngcontent-%COMP%]{display:flex;align-items:center;gap:6px;flex-wrap:wrap;padding:6px 8px 6px 14px;margin-bottom:10px;border-radius:8px;background:var(--%NS%mat-sys-inverse-surface);color:var(--%NS%mat-sys-inverse-on-surface);--%NS%mat-button-text-label-text-color:var(--%NS%mat-sys-inverse-on-surface)}.bulk[_ngcontent-%COMP%]   .sep[_ngcontent-%COMP%]{width:1px;height:20px;background:#fff3;margin:0 4px}.bulk[_ngcontent-%COMP%]   kbd[_ngcontent-%COMP%]{background:transparent;color:inherit;border-color:#ffffff4d}.hint[_ngcontent-%COMP%]{margin:10px 2px 0}.sw[_ngcontent-%COMP%]{display:inline-flex;align-items:center;gap:10px}.swt[_ngcontent-%COMP%]{display:flex;flex-direction:column;line-height:1.25}.swt[_ngcontent-%COMP%]   .v[_ngcontent-%COMP%]{font-weight:600}.dh[_ngcontent-%COMP%]{display:flex;align-items:center;gap:6px;margin:0 0 12px}.dh[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:16px;width:16px;height:16px}.grow[_ngcontent-%COMP%]{flex:1;min-width:0}.nm[_ngcontent-%COMP%]{min-width:170px;white-space:nowrap}.nw[_ngcontent-%COMP%]{white-space:nowrap}.stc[_ngcontent-%COMP%]{min-width:210px}.swt[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:2px;min-width:0}.swv[_ngcontent-%COMP%]{font-weight:600;white-space:nowrap}.swt[_ngcontent-%COMP%]   .small[_ngcontent-%COMP%]{white-space:nowrap}.blk[_ngcontent-%COMP%]{display:inline-flex;align-items:center;gap:10px;justify-content:flex-end}.blk[_ngcontent-%COMP%]   .bar[_ngcontent-%COMP%]{width:56px}.board[_ngcontent-%COMP%]{display:grid;grid-template-columns:repeat(3,minmax(250px,1fr));gap:16px;align-items:start;overflow-x:auto}.col[_ngcontent-%COMP%]{background:var(--%NS%fill);border-radius:14px;padding:10px}.colh[_ngcontent-%COMP%]{display:flex;align-items:center;gap:8px;padding:4px 6px 12px;font-size:13.5px}.cdot[_ngcontent-%COMP%]{width:8px;height:8px;border-radius:50%;background:var(--%NS%mat-sys-outline)}.cdot.review[_ngcontent-%COMP%]{background:var(--%NS%amber)}.cdot.live[_ngcontent-%COMP%]{background:var(--%NS%good)}.cnt[_ngcontent-%COMP%]{font:600 12px/1 var(--%NS%ff-mono);padding:4px 8px;border-radius:10px;background:var(--%NS%card);color:var(--%NS%ink)}.cc[_ngcontent-%COMP%]{display:inline-flex;align-items:center;gap:4px;font:600 12px/1 var(--%NS%ff);color:var(--%NS%mat-sys-error)}.cc[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:15px;width:15px;height:15px}.sc[_ngcontent-%COMP%]{display:inline-grid;place-items:center;min-width:20px;height:20px;padding:0 6px;margin-left:6px;border-radius:999px;background:#10182812;font:600 11.5px/1 var(--%NS%ff-mono);color:inherit}.seg[_ngcontent-%COMP%]   button.on[_ngcontent-%COMP%]   .sc[_ngcontent-%COMP%]{background:color-mix(in srgb,var(--%NS%mat-sys-primary) 14%,var(--%NS%card))}.plus[_ngcontent-%COMP%]{margin:0 5px;color:var(--%NS%mat-sys-on-surface-variant);font-weight:400}.gc[_ngcontent-%COMP%]{font:500 11px/1 var(--%NS%ff-mono);color:var(--%NS%text-3);margin-left:6px}.rhb[_ngcontent-%COMP%]{display:flex;align-items:center;gap:4px}.mx[_ngcontent-%COMP%]   tfoot[_ngcontent-%COMP%]   th[_ngcontent-%COMP%], .mx[_ngcontent-%COMP%]   tfoot[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{border-bottom:0;border-top:1px solid var(--%NS%hair);background:var(--%NS%mat-sys-surface-container-low)}.mx[_ngcontent-%COMP%]   td.ft[_ngcontent-%COMP%]{font:600 12px/1 var(--%NS%ff-mono);color:var(--%NS%mat-sys-error)}.drop[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:8px;min-height:120px;border-radius:8px;transition:background .15s,outline-color .15s;outline:1.5px dashed transparent;outline-offset:2px}.drop.cdk-drop-list-receiving[_ngcontent-%COMP%]{outline-color:var(--%NS%mat-sys-outline)}.drop.cdk-drop-list-dragging[_ngcontent-%COMP%]{background:color-mix(in srgb,var(--%NS%mat-sys-primary) 6%,transparent);outline-color:var(--%NS%mat-sys-primary)}.card[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:10px;padding:14px;border:1px solid var(--%NS%card-line);border-radius:10px;background:var(--%NS%card);cursor:pointer;box-shadow:var(--%NS%shadow-1);transition:box-shadow .15s,border-color .15s}.card[_ngcontent-%COMP%]:hover{box-shadow:var(--%NS%shadow-2);border-color:#d0d5dd}.card.draggable[_ngcontent-%COMP%]{cursor:grab}.card.clash[_ngcontent-%COMP%]{border-color:color-mix(in srgb,var(--%NS%mat-sys-error) 35%,transparent)}.card.cdk-drag-preview[_ngcontent-%COMP%]{box-shadow:0 16px 32px #10182838;border-color:var(--%NS%mat-sys-primary)}.foot[_ngcontent-%COMP%]{display:flex;align-items:center;gap:10px;padding-top:10px;border-top:1px solid var(--%NS%hair)}.mx[_ngcontent-%COMP%]{border-collapse:collapse;width:100%;min-width:900px;font-variant-numeric:tabular-nums}.mx[_ngcontent-%COMP%]   th[_ngcontent-%COMP%], .mx[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{border-bottom:1px solid var(--%NS%hair);padding:9px 6px;text-align:center;font-weight:500}.mx[_ngcontent-%COMP%]   thead[_ngcontent-%COMP%]   th[_ngcontent-%COMP%]{background:var(--%NS%mat-sys-surface-container-low)}.mx[_ngcontent-%COMP%]   .grp[_ngcontent-%COMP%]{border-left:1px solid var(--%NS%hair);font:600 12px/1 Geist,sans-serif;color:var(--%NS%mat-sys-on-surface-variant);padding-top:12px}.mx[_ngcontent-%COMP%]   .vh[_ngcontent-%COMP%]{font-size:12px;color:var(--%NS%mat-sys-on-surface-variant);font-weight:500}.mx[_ngcontent-%COMP%]   .gs[_ngcontent-%COMP%]{border-left:1px solid var(--%NS%hair)}.mx[_ngcontent-%COMP%]   .rh[_ngcontent-%COMP%], .mx[_ngcontent-%COMP%]   .corner[_ngcontent-%COMP%]{text-align:left;padding-left:16px;min-width:160px;font-weight:400}.mx[_ngcontent-%COMP%]   .corner[_ngcontent-%COMP%]{font-weight:600;font-size:12px;color:var(--%NS%mat-sys-on-surface-variant)}.mx[_ngcontent-%COMP%]   td.m-ok[_ngcontent-%COMP%]{color:var(--%NS%mat-sys-primary);background:color-mix(in srgb,var(--%NS%mat-sys-primary) 7%,var(--%NS%card))}.mx[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]   mat-icon[_ngcontent-%COMP%]{font-size:18px;width:18px;height:18px;vertical-align:middle}.no[_ngcontent-%COMP%]{display:inline-block;width:10px;height:2px;border-radius:1px;background:#b4bbc7;vertical-align:middle}.ok-i[_ngcontent-%COMP%]{font-size:16px;width:16px;height:16px;color:var(--%NS%mat-sys-primary)}`]})};export{An as Rules};