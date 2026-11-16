package p031s0;

import C.a;
import Z.I;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import androidx.recyclerview.widget.RecyclerView;
import com.fortid.cryptowallet.R;
import com.google.android.material.carousel.CarouselLayoutManager;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class b extends I {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Paint f3034a;
    public final List b;

    public b() {
        Paint paint = new Paint();
        this.f3034a = paint;
        this.b = Collections.unmodifiableList(new ArrayList());
        paint.setStrokeWidth(5.0f);
        paint.setColor(-65281);
    }

    @Override // Z.I
    public final void b(Canvas canvas, RecyclerView recyclerView) {
        int iG;
        int iD;
        int iE;
        int iF;
        Paint paint = this.f3034a;
        paint.setStrokeWidth(recyclerView.getResources().getDimension(R.dimen.m3_carousel_debug_keyline_width));
        Iterator it = this.b.iterator();
        while (it.hasNext()) {
            ((d) it.next()).getClass();
            ThreadLocal threadLocal = a.f43a;
            float f = 1.0f - 0.0f;
            paint.setColor(Color.argb((int) ((Color.alpha(-16776961) * 0.0f) + (Color.alpha(-65281) * f)), (int) ((Color.red(-16776961) * 0.0f) + (Color.red(-65281) * f)), (int) ((Color.green(-16776961) * 0.0f) + (Color.green(-65281) * f)), (int) ((Color.blue(-16776961) * 0.0f) + (Color.blue(-65281) * f))));
            if (((CarouselLayoutManager) recyclerView.getLayoutManager()).A0()) {
                c cVar = ((CarouselLayoutManager) recyclerView.getLayoutManager()).f1735q;
                switch (cVar.b) {
                    case 0:
                        iG = 0;
                        break;
                    default:
                        iG = cVar.f3036c.G();
                        break;
                }
                float f2 = iG;
                c cVar2 = ((CarouselLayoutManager) recyclerView.getLayoutManager()).f1735q;
                switch (cVar2.b) {
                    case 0:
                        iD = cVar2.f3036c.f670o;
                        break;
                    default:
                        CarouselLayoutManager carouselLayoutManager = cVar2.f3036c;
                        iD = carouselLayoutManager.f670o - carouselLayoutManager.D();
                        break;
                }
                canvas.drawLine(0.0f, f2, 0.0f, iD, paint);
            } else {
                c cVar3 = ((CarouselLayoutManager) recyclerView.getLayoutManager()).f1735q;
                switch (cVar3.b) {
                    case 0:
                        iE = cVar3.f3036c.E();
                        break;
                    default:
                        iE = 0;
                        break;
                }
                float f3 = iE;
                c cVar4 = ((CarouselLayoutManager) recyclerView.getLayoutManager()).f1735q;
                switch (cVar4.b) {
                    case 0:
                        CarouselLayoutManager carouselLayoutManager2 = cVar4.f3036c;
                        iF = carouselLayoutManager2.f669n - carouselLayoutManager2.F();
                        break;
                    default:
                        iF = cVar4.f3036c.f669n;
                        break;
                }
                canvas.drawLine(f3, 0.0f, iF, 0.0f, paint);
            }
        }
    }
}
