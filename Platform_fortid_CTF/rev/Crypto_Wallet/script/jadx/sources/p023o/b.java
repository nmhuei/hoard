package p023o;

import java.util.Iterator;
import java.util.NoSuchElementException;

/* JADX INFO: loaded from: classes.dex */
public final class b implements Iterator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2901a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2902c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f2903d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ Object f2904e;

    public b(int i2) {
        this.f2901a = i2;
    }

    @Override // java.util.Iterator
    public final boolean hasNext() {
        return this.b < this.f2901a;
    }

    @Override // java.util.Iterator
    public final Object next() {
        Object objF;
        if (!hasNext()) {
            throw new NoSuchElementException();
        }
        int i2 = this.b;
        switch (this.f2903d) {
            case 0:
                objF = ((f) this.f2904e).f(i2);
                break;
            case 1:
                objF = ((f) this.f2904e).i(i2);
                break;
            default:
                objF = ((g) this.f2904e).f2911h[i2];
                break;
        }
        this.b++;
        this.f2902c = true;
        return objF;
    }

    @Override // java.util.Iterator
    public final void remove() {
        if (!this.f2902c) {
            throw new IllegalStateException("Call next() before removing an element.");
        }
        int i2 = this.b - 1;
        this.b = i2;
        switch (this.f2903d) {
            case 0:
                ((f) this.f2904e).g(i2);
                break;
            case 1:
                ((f) this.f2904e).g(i2);
                break;
            default:
                ((g) this.f2904e).a(i2);
                break;
        }
        this.f2901a--;
        this.f2902c = false;
    }

    /* JADX WARN: 'this' call moved to the top of the method (can break code semantics) */
    public b(g gVar) {
        this(gVar.f2912i);
        this.f2903d = 2;
        this.f2904e = gVar;
    }

    /* JADX WARN: 'this' call moved to the top of the method (can break code semantics) */
    public b(f fVar, int i2) {
        this(fVar.f2918i);
        this.f2903d = i2;
        switch (i2) {
            case 1:
                this.f2904e = fVar;
                this(fVar.f2918i);
                break;
            default:
                this.f2904e = fVar;
                break;
        }
    }
}
