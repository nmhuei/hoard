package Z;

/* JADX INFO: loaded from: classes.dex */
public final class X {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f688a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f689c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f690d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f691e;
    public boolean f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f692h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f693i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f694j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f695k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f696l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public long f697m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f698n;

    public final void a(int i2) {
        if ((this.f690d & i2) != 0) {
            return;
        }
        throw new IllegalStateException("Layout state should be one of " + Integer.toBinaryString(i2) + " but it is " + Integer.toBinaryString(this.f690d));
    }

    public final int b() {
        return this.g ? this.b - this.f689c : this.f691e;
    }

    public final String toString() {
        return "State{mTargetPosition=" + this.f688a + ", mData=null, mItemCount=" + this.f691e + ", mIsMeasuring=" + this.f693i + ", mPreviousLayoutItemCount=" + this.b + ", mDeletedInvisibleItemCountSincePreviousLayout=" + this.f689c + ", mStructureChanged=" + this.f + ", mInPreLayout=" + this.g + ", mRunSimpleAnimations=" + this.f694j + ", mRunPredictiveAnimations=" + this.f695k + '}';
    }
}
