package androidx.fragment.app;

import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.util.Log;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final class v implements LayoutInflater.Factory2 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final G f1436a;

    public v(G g) {
        this.f1436a = g;
    }

    @Override // android.view.LayoutInflater.Factory
    public final View onCreateView(String str, Context context, AttributeSet attributeSet) {
        return onCreateView(null, str, context, attributeSet);
    }

    @Override // android.view.LayoutInflater.Factory2
    public final View onCreateView(View view, String str, Context context, AttributeSet attributeSet) {
        boolean zIsAssignableFrom;
        L lF;
        boolean zEquals = FragmentContainerView.class.getName().equals(str);
        G g = this.f1436a;
        if (zEquals) {
            return new FragmentContainerView(context, attributeSet, g);
        }
        if (!"fragment".equals(str)) {
            return null;
        }
        String attributeValue = attributeSet.getAttributeValue(null, "class");
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, S.a.f594a);
        if (attributeValue == null) {
            attributeValue = typedArrayObtainStyledAttributes.getString(0);
        }
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(1, -1);
        String string = typedArrayObtainStyledAttributes.getString(2);
        typedArrayObtainStyledAttributes.recycle();
        if (attributeValue != null) {
            try {
                zIsAssignableFrom = AbstractComponentCallbacksC0075q.class.isAssignableFrom(A.b(context.getClassLoader(), attributeValue));
            } catch (ClassNotFoundException unused) {
                zIsAssignableFrom = false;
            }
            if (zIsAssignableFrom) {
                int id = view != null ? view.getId() : 0;
                if (id == -1 && resourceId == -1 && string == null) {
                    throw new IllegalArgumentException(attributeSet.getPositionDescription() + ": Must specify unique android:id, android:tag, or have a parent with an id for " + attributeValue);
                }
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qZ = resourceId != -1 ? g.z(resourceId) : null;
                if (abstractComponentCallbacksC0075qZ == null && string != null) {
                    H0.n nVar = g.f1250c;
                    ArrayList arrayList = (ArrayList) nVar.f260a;
                    int size = arrayList.size() - 1;
                    while (true) {
                        if (size >= 0) {
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = (AbstractComponentCallbacksC0075q) arrayList.get(size);
                            if (abstractComponentCallbacksC0075q != null && string.equals(abstractComponentCallbacksC0075q.f1423x)) {
                                abstractComponentCallbacksC0075qZ = abstractComponentCallbacksC0075q;
                                break;
                            }
                            size--;
                        } else {
                            Iterator it = ((HashMap) nVar.b).values().iterator();
                            while (true) {
                                if (!it.hasNext()) {
                                    abstractComponentCallbacksC0075qZ = null;
                                    break;
                                }
                                L l2 = (L) it.next();
                                if (l2 != null) {
                                    abstractComponentCallbacksC0075qZ = l2.f1296c;
                                    if (string.equals(abstractComponentCallbacksC0075qZ.f1423x)) {
                                        break;
                                    }
                                }
                            }
                        }
                    }
                }
                if (abstractComponentCallbacksC0075qZ == null && id != -1) {
                    abstractComponentCallbacksC0075qZ = g.z(id);
                }
                if (abstractComponentCallbacksC0075qZ == null) {
                    A aB = g.B();
                    context.getClassLoader();
                    abstractComponentCallbacksC0075qZ = aB.a(attributeValue);
                    abstractComponentCallbacksC0075qZ.f1412m = true;
                    abstractComponentCallbacksC0075qZ.f1421v = resourceId != 0 ? resourceId : id;
                    abstractComponentCallbacksC0075qZ.f1422w = id;
                    abstractComponentCallbacksC0075qZ.f1423x = string;
                    abstractComponentCallbacksC0075qZ.f1413n = true;
                    abstractComponentCallbacksC0075qZ.f1417r = g;
                    C0076s c0076s = g.f1265t;
                    abstractComponentCallbacksC0075qZ.f1418s = c0076s;
                    AbstractActivityC0104h abstractActivityC0104h = c0076s.f1427h;
                    abstractComponentCallbacksC0075qZ.f1388C = true;
                    if ((c0076s == null ? null : c0076s.g) != null) {
                        abstractComponentCallbacksC0075qZ.f1388C = true;
                    }
                    lF = g.a(abstractComponentCallbacksC0075qZ);
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "Fragment " + abstractComponentCallbacksC0075qZ + " has been inflated via the <fragment> tag: id=0x" + Integer.toHexString(resourceId));
                    }
                } else {
                    if (abstractComponentCallbacksC0075qZ.f1413n) {
                        throw new IllegalArgumentException(attributeSet.getPositionDescription() + ": Duplicate id 0x" + Integer.toHexString(resourceId) + ", tag " + string + ", or parent id 0x" + Integer.toHexString(id) + " with another fragment for " + attributeValue);
                    }
                    abstractComponentCallbacksC0075qZ.f1413n = true;
                    abstractComponentCallbacksC0075qZ.f1417r = g;
                    C0076s c0076s2 = g.f1265t;
                    abstractComponentCallbacksC0075qZ.f1418s = c0076s2;
                    AbstractActivityC0104h abstractActivityC0104h2 = c0076s2.f1427h;
                    abstractComponentCallbacksC0075qZ.f1388C = true;
                    if ((c0076s2 == null ? null : c0076s2.g) != null) {
                        abstractComponentCallbacksC0075qZ.f1388C = true;
                    }
                    lF = g.f(abstractComponentCallbacksC0075qZ);
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "Retained Fragment " + abstractComponentCallbacksC0075qZ + " has been re-attached via the <fragment> tag: id=0x" + Integer.toHexString(resourceId));
                    }
                }
                ViewGroup viewGroup = (ViewGroup) view;
                T.c cVar = T.d.f599a;
                T.d.b(new T.a(abstractComponentCallbacksC0075qZ, "Attempting to use <fragment> tag to add fragment " + abstractComponentCallbacksC0075qZ + " to container " + viewGroup));
                T.d.a(abstractComponentCallbacksC0075qZ).getClass();
                abstractComponentCallbacksC0075qZ.f1389D = viewGroup;
                lF.k();
                lF.j();
                View view2 = abstractComponentCallbacksC0075qZ.f1390E;
                if (view2 == null) {
                    throw new IllegalStateException("Fragment " + attributeValue + " did not create a view.");
                }
                if (resourceId != 0) {
                    view2.setId(resourceId);
                }
                if (abstractComponentCallbacksC0075qZ.f1390E.getTag() == null) {
                    abstractComponentCallbacksC0075qZ.f1390E.setTag(string);
                }
                abstractComponentCallbacksC0075qZ.f1390E.addOnAttachStateChangeListener(new u(this, lF));
                return abstractComponentCallbacksC0075qZ.f1390E;
            }
        }
        return null;
    }
}
