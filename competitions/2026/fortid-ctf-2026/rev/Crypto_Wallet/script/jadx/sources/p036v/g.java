package p036v;

import android.content.Context;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.util.Log;
import android.util.Xml;
import android.view.LayoutInflater;
import android.view.ViewGroup;
import androidx.constraintlayout.widget.ConstraintLayout;

/* JADX INFO: loaded from: classes.dex */
public final class g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final float f3371a;
    public final float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final float f3372c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final float f3373d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f3374e;

    public g(Context context, XmlResourceParser xmlResourceParser) {
        this.f3371a = Float.NaN;
        this.b = Float.NaN;
        this.f3372c = Float.NaN;
        this.f3373d = Float.NaN;
        this.f3374e = -1;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(Xml.asAttributeSet(xmlResourceParser), q.f3462i);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            if (index == 0) {
                int resourceId = typedArrayObtainStyledAttributes.getResourceId(index, this.f3374e);
                this.f3374e = resourceId;
                String resourceTypeName = context.getResources().getResourceTypeName(resourceId);
                context.getResources().getResourceName(resourceId);
                if ("layout".equals(resourceTypeName)) {
                    new m().b((ConstraintLayout) LayoutInflater.from(context).inflate(resourceId, (ViewGroup) null));
                }
            } else if (index == 1) {
                this.f3373d = typedArrayObtainStyledAttributes.getDimension(index, this.f3373d);
            } else if (index == 2) {
                this.b = typedArrayObtainStyledAttributes.getDimension(index, this.b);
            } else if (index == 3) {
                this.f3372c = typedArrayObtainStyledAttributes.getDimension(index, this.f3372c);
            } else if (index == 4) {
                this.f3371a = typedArrayObtainStyledAttributes.getDimension(index, this.f3371a);
            } else {
                Log.v("ConstraintLayoutStates", "Unknown tag");
            }
        }
        typedArrayObtainStyledAttributes.recycle();
    }
}
