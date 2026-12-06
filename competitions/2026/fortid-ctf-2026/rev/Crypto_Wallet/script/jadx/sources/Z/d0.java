package Z;

import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class d0 extends O {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f732a = false;
    public final /* synthetic */ B b;

    public d0(B b) {
        this.b = b;
    }

    @Override // Z.O
    public final void a(RecyclerView recyclerView, int i2) {
        if (i2 == 0 && this.f732a) {
            this.f732a = false;
            this.b.f();
        }
    }

    @Override // Z.O
    public final void b(RecyclerView recyclerView, int i2, int i3) {
        if (i2 == 0 && i3 == 0) {
            return;
        }
        this.f732a = true;
    }
}
