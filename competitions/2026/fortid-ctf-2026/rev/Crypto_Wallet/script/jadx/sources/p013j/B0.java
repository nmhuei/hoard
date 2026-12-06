package p013j;

/* JADX INFO: loaded from: classes.dex */
public final class B0 implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2586a;
    public final /* synthetic */ F0 b;

    public /* synthetic */ B0(F0 f2, int i2) {
        this.f2586a = i2;
        this.b = f2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f2586a) {
            case 0:
                C0148s0 c0148s0 = this.b.f2600c;
                if (c0148s0 != null) {
                    c0148s0.setListSelectionHidden(true);
                    c0148s0.requestLayout();
                }
                break;
            default:
                F0 f2 = this.b;
                C0148s0 c0148s1 = f2.f2600c;
                if (c0148s1 != null && c0148s1.isAttachedToWindow() && f2.f2600c.getCount() > f2.f2600c.getChildCount() && f2.f2600c.getChildCount() <= f2.f2608m) {
                    f2.f2621z.setInputMethodMode(2);
                    f2.h();
                    break;
                }
                break;
        }
    }
}
