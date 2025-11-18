from django.shortcuts import render, redirect
from .models import Expense
from .forms import ExpenseForm
from django.views import View
from django.db.models import Sum
from django.utils import timezone
import calendar


class ExpenseDashboardView(View):
    template_name = 'expense/dashboard.html'

    def get(self, request):
        form = ExpenseForm()
        expenses = Expense.objects.all().order_by('-date')[:50]

        # Chart 1: Expense by Category
        cat_qs = Expense.objects.values('category').order_by('category').annotate(total_amount=Sum('amount'))
        categories = [dict(Expense.CATEGORY_CHOICES)[c['category']] for c in cat_qs]
        cat_totals = [float(c['total_amount']) for c in cat_qs]

        # Chart 2: Monthly Expense for current year
        year = timezone.now().year
        months = list(range(1, 12 + 1))
        month_names = [calendar.month_abbr[m] for m in months]
        monthly_totals_map = {m: 0.0 for m in months}

        monthly = Expense.objects.filter(date__year=year).values_list('date__month').annotate(total=Sum('amount'))
        for m, total in monthly:
            monthly_totals_map[m] = float(total or 0)

        monthly_totals = [monthly_totals_map[m] for m in months]

        context = {
            'form': form,
            'expenses': expenses,
            'chart_cat_labels': categories,
            'chart_cat_data': cat_totals,
            'chart_month_labels': month_names,
            'chart_month_data': monthly_totals,
        }

        return render(request, self.template_name, context)

    def post(self, request):

        # DELETE LOGIC
        if "delete_id" in request.POST:
            Expense.objects.filter(id=request.POST["delete_id"]).delete()
            return redirect("expense:dashboard")

        # EDIT BUTTON CLICK → Load form with instance
        if "edit_id" in request.POST:
            exp = Expense.objects.get(id=request.POST["edit_id"])
            form = ExpenseForm(instance=exp)
            expenses = Expense.objects.all().order_by('-date')[:50]

            return render(request, self.template_name, {
                "form": form,
                "edit_mode": True,
                "edit_id": exp.id,
                "expenses": expenses,
            })

        # UPDATE (Save edited expense)
        if "update_id" in request.POST:
            exp = Expense.objects.get(id=request.POST["update_id"])
            form = ExpenseForm(request.POST, instance=exp)
            if form.is_valid():
                form.save()
                return redirect("expense:dashboard")

        # NORMAL CREATE
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("expense:dashboard")

        # If form invalid, reload list
        expenses = Expense.objects.all().order_by('-date')[:50]
        return render(request, self.template_name, {
            "form": form,
            "expenses": expenses,
        })
