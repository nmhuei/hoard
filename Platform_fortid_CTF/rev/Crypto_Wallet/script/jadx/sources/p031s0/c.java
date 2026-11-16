package p031s0;

import com.google.android.material.carousel.CarouselLayoutManager;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f3035a;
    public final /* synthetic */ int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ CarouselLayoutManager f3036c;

    public c(int i2) {
        this.f3035a = i2;
    }

    public final int a() {
        switch (this.b) {
            case 0:
                return 0;
            default:
                CarouselLayoutManager carouselLayoutManager = this.f3036c;
                if (carouselLayoutManager.B0()) {
                    return carouselLayoutManager.f669n;
                }
                return 0;
        }
    }

    /* JADX WARN: 'this' call moved to the top of the method (can break code semantics) */
    public c(CarouselLayoutManager carouselLayoutManager, int i2) {
        this(1);
        this.b = i2;
        switch (i2) {
            case 1:
                this.f3036c = carouselLayoutManager;
                this(0);
                break;
            default:
                this.f3036c = carouselLayoutManager;
                break;
        }
    }
}
