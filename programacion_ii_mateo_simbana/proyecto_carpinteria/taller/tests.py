from django.contrib.auth.models import Group, Permission, User
from django.test import TestCase
from django.urls import reverse

from taller.models import Categoria, Cliente, Mueble, Pedido


class AccessControlTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        admin_group = Group.objects.create(name='administradores')
        consultant_group = Group.objects.create(name='consultores')
        permissions = Permission.objects.filter(content_type__app_label='taller')
        admin_group.permissions.set(permissions)
        consultant_group.permissions.set(permissions.filter(
            codename__in=[
                'view_categoria', 'view_cliente', 'view_mueble', 'view_pedido',
                'add_mueble', 'change_mueble', 'delete_mueble',
                'add_pedido', 'change_pedido', 'delete_pedido',
            ],
        ))

        cls.administrator = User.objects.create_user(
            username='administrador',
            password='TestPass123!',
        )
        cls.administrator.groups.add(admin_group)
        cls.consultant = User.objects.create_user(
            username='consultor',
            password='TestPass123!',
        )
        cls.consultant.groups.add(consultant_group)
        cls.category = Categoria.objects.create(nombre='Sillas')
        cls.customer = Cliente.objects.create(
            nombre='Ana',
            apellido='Torres',
            telefono='0991111111',
        )
        cls.admin_furniture = Mueble.objects.create(
            nombre='Silla de prueba admin',
            categoria=cls.category,
            precio='75.00',
            creado_por=cls.administrator,
        )
        cls.owned_furniture = Mueble.objects.create(
            nombre='Silla de prueba consultor',
            categoria=cls.category,
            precio='80.00',
            creado_por=cls.consultant,
        )
        cls.admin_order = Pedido.objects.create(
            cliente=cls.customer,
            mueble=cls.admin_furniture,
            creado_por=cls.administrator,
        )
        cls.owned_order = Pedido.objects.create(
            cliente=cls.customer,
            mueble=cls.owned_furniture,
            creado_por=cls.consultant,
        )

    def test_anonymous_user_is_redirected_to_login_for_create(self):
        response = self.client.get(reverse('mueble_create'))

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response['Location'].startswith(reverse('login')))

    def test_consultant_only_sees_controls_for_owned_records(self):
        self.client.login(username='consultor', password='TestPass123!')

        furniture_response = self.client.get(reverse('mueble_list'))
        self.assertContains(
            furniture_response,
            reverse('mueble_update', args=[self.owned_furniture.pk]),
        )
        self.assertNotContains(
            furniture_response,
            reverse('mueble_update', args=[self.admin_furniture.pk]),
        )

        order_response = self.client.get(reverse('pedido_list'))
        self.assertContains(
            order_response,
            reverse('pedido_update', args=[self.owned_order.pk]),
        )
        self.assertNotContains(
            order_response,
            reverse('pedido_update', args=[self.admin_order.pk]),
        )

    def test_consultant_cannot_edit_another_users_records(self):
        self.client.login(username='consultor', password='TestPass123!')

        furniture_response = self.client.get(
            reverse('mueble_update', args=[self.admin_furniture.pk]),
        )
        order_response = self.client.get(
            reverse('pedido_update', args=[self.admin_order.pk]),
        )

        self.assertEqual(furniture_response.status_code, 403)
        self.assertEqual(order_response.status_code, 403)

    def test_administrator_group_can_edit_records_created_by_others(self):
        self.client.login(username='administrador', password='TestPass123!')

        furniture_response = self.client.get(
            reverse('mueble_update', args=[self.owned_furniture.pk]),
        )
        order_response = self.client.get(
            reverse('pedido_update', args=[self.owned_order.pk]),
        )

        self.assertEqual(furniture_response.status_code, 200)
        self.assertEqual(order_response.status_code, 200)

    def test_consultant_cannot_create_categories(self):
        self.client.login(username='consultor', password='TestPass123!')

        response = self.client.get(reverse('categoria_create'))

        self.assertEqual(response.status_code, 403)
